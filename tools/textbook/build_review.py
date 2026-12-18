"""承認前の代表ページだけを組版する。全冊のHTML・PDFには書き込まない。"""
import base64
from collections import Counter
from contextlib import ExitStack
from functools import cache
from html import escape, unescape
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from typing import NamedTuple
from xml.etree import ElementTree
from zipfile import ZipFile

import pymupdf as fitz
from PIL import Image

import exercise_layout as exercise
import html_components
from build import plain_symbols, read_markdown, typographic_parts
from figure_numbers import figure_numbers
from v6.publication import heading
from v6.publish import finish_pdf
from v6.template import DOCS, HERE, HTML, PDF, data_url, document, frame, page, read_slides, slide


class Sample(NamedTuple):
    chapter: str
    old: int
    current: int
    first: str
    last: str
    title: str
    slide_no: int = 0


# 抜粋の両端は原稿のIDで固定。ページ番号は旧版と現行版の見比べに使う。
SAMPLES = [
    Sample('front', 9, 8, 'p009-b01', 'p009-b07', 'コースの目標', 4),
    Sample('front', 11, 10, 'p011-b01', 'p011-b12', 'コースの位置付けと受講条件', 6),
    Sample('01', 18, 16, 'p018-b01', 'p018-b05', 'フレームワークとは', 10),
    Sample('02', 40, 36, 'p038-b01', 'p038-b09', 'MVCと画面遷移', 19),
    Sample('03', 111, 100, 'p095-b01', 'p095-b05', 'findByPriceの定義と呼び出し', 34),
    Sample('03', 113, 101, 'p097-b01', 'p097-b09', 'メソッド名の注意点とNG例'),
    Sample('03', 119, 107, 'p101-b11', 'p102-b04', '検索条件と検索結果の赤枠'),
    Sample('03', 120, 108, 'p103-b01', 'p103-b09', 'その他の条件検索', 36),
    Sample('03', 129, 116, 'p110-b04', 'p110-b09', 'コードの読み方'),
    Sample('03', 146, 131, 'p125-b01', 'p125-b05', 'Serviceクラスの役割', 40),
    Sample('03', 147, 132, 'p126-b01', 'p126-b17', 'リモコンと本体の例え'),
    Sample('04', 175, 158, 'p144-b05', 'p145-b06', 'セッションの解説とHTML'),
    Sample('04', 190, 171, 'p156-b01', 'p156-b04', 'ログイン処理のJavaとHTML'),
    Sample('ex04', 31, 27, 'p031-b01', 'p031-b12', '演習4.1　ログイン機能の実装'),
    Sample('ex06', 53, 47, 'p051-b01', 'p052-b03', '演習6.1　エンティティとヒント'),
]


@cache
def chapter(key):
    folder = DOCS / 'chapters' / key
    nodes, figures, order = read_markdown(folder / 'chapter.md')
    layout = json.loads((folder / 'source-layout.json').read_text('utf-8'))
    config = json.loads((folder / 'source.json').read_text('utf-8'))
    specs, used = html_components.component_specs(folder, dict(config, native_pages=[]), layout, nodes, figures, order)
    numbers = figure_numbers(config, layout, nodes, figures, order)
    entries = [k for src in order for k in src['entries']]
    return nodes, figures, entries, layout, config, {s['anchor']: s for s in specs}, used, numbers


def prose(parts, layout):
    # 原稿の文字色と強調範囲を保持する。角括弧を含む赤字も分断しない。
    result = []
    previous = ''
    for text, style in typographic_parts(parts, keep_lines=True):
        if text == '\n':
            if previous.endswith(':'):
                result.append(' ')
            continue
        previous = text
        value = plain_symbols(text).replace('\uf0df', '←')
        span = html_components.meaning_span(value, style, layout)
        if value.startswith(('http://', 'https://')):
            span = f'<a href="{escape(value.strip())}">{span}</a>'
        result.append(span)
    return ''.join(result)


def items(parts, layout, is_exercise):
    for marker, values in exercise.items(parts, keep_lines=True):
        label, depth = exercise.list_label(marker) if is_exercise else (plain_symbols(marker), 0)
        yield (f'<p class="item level-{depth}"><span class="mark">{escape(label)}</span>'
               f'{prose(values, layout)}</p>')


def verify_slide(ch, key, title, content):
    """図形の配置順は変えても、旧スライドの各段落と全ての文字を残す。"""
    path = DOCS / 'chapters' / ch / 'assets' / (key + '.sldx')
    with ZipFile(path) as package:
        root = ElementTree.fromstring(package.read('ppt/slides/slide1.xml'))
    paragraphs = [''.join(t.text or '' for t in p.findall('.//{*}t')) for p in root.findall('.//{*}p')]
    original = ''.join(''.join(paragraphs).split())
    restored = ''.join(unescape(re.sub(r'<[^>]+>', '', title + content)).split())
    if Counter(original) != Counter(restored) or any(''.join(p.split()) not in restored for p in paragraphs):
        raise ValueError(f'{key} の文言が旧版と異なります')


def render_page(sample, slide_source):
    ch = sample.chapter
    nodes, figures, order, layout, config, cards, used, numbers = chapter(ch)
    is_exercise = config.get('kind') == 'exercise'
    header = 'はじめに' if ch == 'front' else heading(nodes[order[1]]['text'])
    extras = config.get('typography', {}).get('minor_heading_extra_space', {})
    originals = {f['id']: f for f in layout['figures']}
    keys = order[order.index(sample.first):order.index(sample.last) + 1]
    body = []
    covered = set()
    projection = ''
    for i, key in enumerate(keys):
        if key in covered or key in used and key not in cards:
            continue
        ids = [key]
        if key in cards:
            card = cards[key]
            ids = card['consume']
            style = f'width:{card["width"]:.3f}pt;margin-left:{card["offset"]:.3f}pt'
            html = card['html'].replace('<section ', f'<section style="{style}" ', 1)
        elif key in slide_source:
            if projection or not sample.slide_no:
                raise ValueError('スライドが重複または番号が未設定 ' + key)
            title, content, kind = slide_source.pop(key)
            verify_slide(ch, key, title, content)
            projection = slide(key, title, content, kind, number=sample.slide_no)
            html = frame(projection)
        elif key in figures:
            compact = config.get('illustrations', {}).get(key)
            caption = ''
            if compact:
                ids.append(compact['caption_id'])
                label = nodes[ids[-1]]['text']
                caption = f'<figcaption>{escape(label)}</figcaption>'
                width, offset = compact['width'], 0
            else:
                original = originals[key]
                box = original['box']
                width, offset = box[2] - box[0], box[0] - 85.104
                label = original['name']
            url = data_url(DOCS / 'chapters' / ch / figures[key])
            html = (f'<figure style="margin-left:{offset - 6:.2f}pt"><div>{numbers[key]["number"]}</div>'
                    f'<img alt="{escape(label)}" src="{url}" style="width:{width:.2f}pt">{caption}</figure>')
        else:
            node = nodes[key]
            parts, raw = node['parts'], node['text'].strip()
            if exercise.HINT.fullmatch(raw):
                rows = []
                for following in keys[i+1:]:
                    child = nodes.get(following)
                    if not child or not exercise.ITEM.match(child['text']):
                        break
                    ids.append(following)
                    rows.extend(items(child['parts'], layout, True))
                html = '<aside><h4>ヒント</h4>' + ''.join(rows) + '</aside>'
            elif node['attrs'].get('exercise-warning') == 'true':
                label, message = raw.split('　', 1)
                html = f'<div class="warning"><span>{label}</span><span>{escape(message)}</span></div>'
            elif is_exercise and (step := exercise.STEP.match(raw)):
                text = escape(raw[step.end():])
                html = f'<h3 class="instruction"><span>{step[0].strip()}</span>{text}</h3>'
            elif exercise.ITEM.match(raw):
                html = ''.join(items(parts, layout, is_exercise))
                if ch == 'front' and raw.endswith('いるか、'):
                    # 原稿の続きの行は、箇条書きの本文に揃えて折り返す。
                    ids.append(keys[i+1])
                    html = html.removesuffix('</p>') + '<br>' + prose(nodes[ids[1]]['parts'], layout) + '</p>'
            elif node['kind'] == 'heading':
                if i == 0 and (sample.slide_no or is_exercise):
                    html = f'<h2 class="section">{escape(heading(raw))}</h2>'
                else:
                    margin = f' style="margin-top:{18 + extras[key]}pt"' if key in extras else ''
                    html = f'<h3 class="minor"{margin}>{prose(parts, layout)}</h3>'
            else:
                cls = 'note' if raw.startswith(('※', 'http')) else 'para'
                html = f'<p class="{cls}">{prose(parts, layout)}</p>'
        if covered.intersection(ids):
            raise ValueError('重複した原稿 ' + key)
        covered.update(ids)
        body.append(html.replace('>', f' data-ids="{" ".join(ids)}">', 1))
    if covered != set(keys) or bool(sample.slide_no) != bool(projection):
        raise ValueError(f'{sample.title} の原稿と出力範囲が不一致 {set(keys) ^ covered}')
    kind = 'body-page' + (' exercise' if is_exercise else '')
    result = page('\n'.join(body), kind, header, sample.current)
    return result.replace('<section ', f'<section id="proof-{ch}-{sample.current}" ', 1), projection


def proofs():
    source = read_slides(DOCS / 'review-slides.md')
    pages, slides = zip(*(render_page(sample, source) for sample in SAMPLES))
    if source:
        raise ValueError('未使用のスライド ' + str(source.keys()))
    return (document('Spring Boot 入門　代表ページ', ''.join(pages), review=True),
            document('Spring Boot 入門　代表スライド', ''.join(slides), deck=True, review=True))


def picture(pdf, number, box=None):
    """比較画面は各PDFの描画を無劣化で埋め込み、ネットワークなしでも表示する。"""
    page_obj = pdf[number - 1]
    scale = 2.4 if box is None else 1600 / (box[2] - box[0])
    pix = page_obj.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=box)
    with BytesIO() as buf:
        Image.frombytes('RGB', (pix.width, pix.height), pix.samples).save(buf, 'WEBP', lossless=True)
        return base64.b64encode(buf.getvalue()).decode('ascii')


def compare(folder):
    records, slides = [], []
    # 改ページの違いで、現行版の隣のページにも説明があるケース。
    adjacent = {101: 102, 107: 106, 132: 131}
    with ExitStack() as stack:
        def load(path):
            return stack.enter_context(fitz.open(path))

        old = {k: load(PDF.parent / 'textbook' / k / 'flow.pdf') for k in ('textbook', 'exercise')}
        current = {k: load(PDF / (k + '.pdf')) for k in old}
        book = load(folder / 'book.pdf')
        deck = load(folder / 'slides.pdf')
        previous = load(PDF / 'slides.pdf')
        for i, sample in enumerate(SAMPLES, 1):
            ch, n = sample.chapter, sample.current
            kind = 'exercise' if ch.startswith('ex') else 'textbook'
            group = '演習' if kind == 'exercise' else '本冊'
            label = f'{group} {n}ページ'
            record = dict(id=f'{"ex" if kind == "exercise" else "book"}-{n}', group=group,
                          number=n, title=sample.title, anchor=f'proof-{ch}-{n}', page=i, images=[
                              [f'{group} {sample.old}ページ', picture(old[kind], sample.old)],
                              [label, picture(current[kind], n)],
                              [label, picture(book, i)]])
            if n in adjacent:
                extra = adjacent[n]
                record['extra'] = [f'{extra}ページ', picture(current[kind], extra)]
            records.append(record)
            if sample.slide_no:
                _, _, entries, layout, *_ = chapter(ch)
                key = entries[entries.index(sample.first) + 1]
                box = next(f['box'] for f in layout['figures'] if f['id'] == key)
                j, no = len(slides) + 1, sample.slide_no
                slides.append(dict(id=f'slide-{no}', group='スライド', number=no, title=sample.title,
                                   anchor='slide-' + key, page=j, images=[
                                       [f'本冊 {sample.old}ページ（4:3）', picture(old[kind], sample.old, box)],
                                       [f'{no}枚目（16:9）', picture(previous, no, previous[no-1].rect)],
                                       [f'{no}枚目（16:9）', picture(deck, j, deck[j-1].rect)]]))
    source = (HERE / 'review.html').read_text('utf-8')
    data = json.dumps(records + slides, ensure_ascii=False).replace('<', r'\u003c')
    (folder / 'review.html').write_text(source.replace('/* 原稿と各版の画像 */[]', data),
                                        encoding='utf-8', newline='\n')


def build_review():
    HTML.mkdir(parents=True, exist_ok=True)
    PDF.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=HTML.parent) as temp:
        folder = Path(temp)
        for name, source in zip(('book', 'slides'), proofs()):
            html = folder / f'{name}.html'
            raw = folder / f'{name}.raw.pdf'
            html.write_text(source, encoding='utf-8', newline='\n')
            result = subprocess.run(['node', HERE / 'print.cjs', html, raw], check=True,
                                    stdout=subprocess.PIPE, encoding='utf-8')
            report = json.loads(result.stdout)
            titles = []
            for sample in SAMPLES:
                if name == 'slides':
                    if not sample.slide_no:
                        continue
                    number = f'スライド {sample.slide_no}'
                else:
                    number = ('演習 ' if sample.chapter.startswith('ex') else '本冊 ') + str(sample.current)
                titles.append(f'{number}　{sample.title}')
            if report['count'] != len(titles):
                raise ValueError('代表ページの枚数が変わりました')
            report['outline'] = [[1, title, i] for i, title in enumerate(titles, 1)]
            # Edgeの印刷時に文字の輪郭が別の文字として二重に入るのを防ぐ。
            if name == 'book':
                with fitz.open(raw) as book:
                    html_components.finish_prose_emphasis(book, source)
                    book.save(folder / 'emphasis.pdf')
                raw = folder / 'emphasis.pdf'
            finish_pdf(raw, folder / f'{name}.pdf', report)
        compare(folder)
        for name in ('book', 'slides'):
            for path, suffix in ((HTML, '.html'), (PDF, '.pdf')):
                (folder / (name + suffix)).replace(path / ('review-' + name + suffix))
        (folder / 'review.html').replace(HTML / 'review.html')


if __name__ == '__main__':
    build_review()
