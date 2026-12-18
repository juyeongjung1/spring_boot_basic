"""原稿を実際のフォントで組版し、内容とリンクを検査した後で公開用ファイルを置き換える。"""
from collections import Counter
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import pymupdf as fitz

import html_components
from build import read_markdown
from .book import book
from .publication import make_deck, metadata
from .template import DOCS, HERE, HTML, PDF


def finish_pdf(raw, output, report):
    with fitz.open(raw) as doc:
        for page in doc:
            for link in page.get_links():
                if link['kind'] == fitz.LINK_NAMED:
                    # Edgeの名前付きアンカーを、各ページの先頭に移動するPDF内リンクにする。
                    page.update_link(dict(link, kind=fitz.LINK_GOTO, to=fitz.Point(0, 0)))
        doc.set_toc(report['outline'])
        doc.save(output, garbage=4, deflate=True, use_objstms=1)

    width, height = (960, 540) if output.stem == 'slides' else (595.3, 841.9)
    with fitz.open(output) as doc:
        if len(doc) != report['count'] or doc.get_toc() != report['outline']:
            raise ValueError(f'{output.name} の枚数またはしおりがHTMLと異なります')
        if report.get('titleSize'):
            # A4自体は正しくても、印刷時に内容が一律縮小されることがある。
            size = max(span['size'] for block in doc[0].get_text('dict', flags=0)['blocks']
                       for line in block['lines'] for span in line['spans'])
            if abs(size - report['titleSize']) > .1:
                raise ValueError(f'{output.name} の印刷倍率が異なります　表紙 {size:.2f}pt')
        links = Counter()
        for i, page in enumerate(doc, 1):
            if abs(page.rect.width - width) > .5 or abs(page.rect.height - height) > .5:
                raise ValueError(f'{i}ページの用紙寸法が異なります')
            for link in page.get_links():
                target = link['uri'] if link['kind'] == fitz.LINK_URI else link['page'] + 1
                links[i, target] += 1
        expected = Counter(map(tuple, report['links']))
        if expected != links:
            raise ValueError(f'PDFリンクの不一致　不足 {expected - links}　余分 {links - expected}')
        print(f'{output.name}　{len(doc)}ページ　しおり{len(doc.get_toc())}件　リンク{links.total()}件')


def render(folder, name, source):
    html = folder / f'{name}.html'
    raw = folder / f'{name}.raw.pdf'
    manuscript = html if name == 'slides' else folder / 'manuscript.html'
    manuscript.write_text(source, encoding='utf-8', newline='\n')
    cmd = ['node', HERE / 'print.cjs', manuscript, raw]
    if name != 'slides':
        cmd.append(html)
    run = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, encoding='utf-8')
    if name != 'slides':
        # 用紙全体で文字の字送りを維持し、強調はPDFの描画モードで加える。
        with fitz.open(raw) as doc:
            html_components.finish_prose_emphasis(doc, source)
            doc.save(folder / 'emphasis.pdf')
        raw = folder / 'emphasis.pdf'
    finish_pdf(raw, folder / f'{name}.pdf', json.loads(run.stdout))


def publish(name, collection):
    keys = collection['parts']
    chapters = {key: read_markdown(DOCS / 'chapters' / key / 'chapter.md') for key in keys}
    meta = metadata(chapters[keys[0]], chapters[keys[-1]])
    HTML.mkdir(parents=True, exist_ok=True)
    PDF.mkdir(parents=True, exist_ok=True)
    # 画像の相対パスが変わらないよう、出力先と同じ深さで組版する。
    with TemporaryDirectory(dir=HTML.parent) as temp:
        folder = Path(temp)
        slides = {}
        outputs = [name]
        if name == 'textbook':
            deck, slides = make_deck(chapters, meta)
            render(folder, 'slides', deck)
            outputs.append('slides')
        render(folder, name, book(collection, chapters, meta, slides))
        for stem in outputs:
            for dest, suffix in ((HTML, '.html'), (PDF, '.pdf')):
                path = folder / (stem + suffix)
                path.replace(dest / path.name)
