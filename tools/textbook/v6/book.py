"""各章のMarkdownを、A4に組む前の本文・図・見出しへ変換する。"""
from html import escape
import json
import re
from urllib.parse import quote, unquote

import exercise_layout
import html_components
from book_index import read_index
from build import plain_symbols, typographic_parts
from code_geometry import FILE_LABEL
from figure_numbers import figure_numbers
from links import URL
from .publication import NOTICE, PUBLISHER, REPLACEMENT, cover_data, heading
from .template import DOCS, divider, document, frame, page, title_page, markdown_html


def annotated(parts):
    # 書体の切り替わりをまたぐURLやキー名を一つの要素にする。
    text = ''.join(t for t, _ in parts)
    pos = 0
    for match in re.finditer(URL.pattern + r'|\[[^][\n]+\]', text):
        token = match[0].rstrip(').,;')
        before = match.start() - pos
        for value, style_id in parts:
            if before <= 0:
                break
            yield value[:before], style_id
            before -= len(value)
        yield token, 'key' if token.startswith('[') else 'link%' + quote(token, safe='')
        end = match.start() + len(token)
        parts = exercise_layout.trim_prefix(parts, end - pos)
        pos = end
    yield from parts


def inline(parts, styles, keep=False):
    html = []
    for value, style_id in annotated(typographic_parts(parts, keep)):
        effects = (style_id or '').split(':')
        style = styles.get(effects[-1], {})
        font = style.get('font', '')
        body = escape(plain_symbols(value).replace('\uf0df', '←')).replace('\n\n', '<br>').replace('\n', '<br>')
        if 'Bold' in font or style.get('stroke') or 'strong' in effects:
            body = '<strong>' + body + '</strong>'
        if 'Italic' in font or 'emph' in effects:
            body = '<em>' + body + '</em>'
        if 'Courier' in font or 'Consolas' in font:
            body = '<code>' + body + '</code>'
        if 'key' in effects:
            body = '<kbd>' + body + '</kbd>'
        if 'underline' in effects:
            body = '<u>' + body + '</u>'
        target = next((unquote(s[5:]) for s in effects if s.startswith('link%')), None)
        if target:
            body = f'<a href="{escape(target)}">{body}</a>'
        html.append(body)
    return ''.join(html)


def paragraph(node, styles, exercise, goal):
    parts = node['parts']
    raw = node['text'].strip()
    keep = node['attrs'].get('keep-lines') == 'true'
    step = exercise_layout.STEP.match(raw)
    if step:
        parts = exercise_layout.trim_prefix(parts, step.end())
        return ('<p class="step"><span class="marker">' + step[0].strip() + '</span>' +
                inline(parts, styles, keep) + '</p>'), 'list'
    if exercise_layout.ITEM.match(raw):
        rows = []
        for marker, values in exercise_layout.items(parts, keep):
            text = inline(values, styles, keep)
            if re.match(r'\d|[a-z]\)|[➀-➉]', marker):
                rows.append(f'<p class="step"><span class="marker">{marker}</span>{text}</p>')
            elif marker:
                level = 3 if marker in ('▪', '・') else 2 if marker in ('o', '○', '●', '⚫') else 1
                if goal:
                    level = 1
                rows.append(f'<p class="bullet level{level}">{text}</p>')
            else:
                rows.append('<p class="continuation">' + text + '</p>')
        return ''.join(rows), 'list'
    kind = 'para'
    if node['attrs'].get('exercise-warning') == 'true':
        kind = 'warning'
    elif FILE_LABEL.fullmatch(raw):
        kind = 'path'
    elif re.match(r'^(?:※|【|https?://|問題\d|演習\d+\.|[①-⑳]|＜)', raw):
        kind = 'note'
    elif exercise and re.match(r'^(動作確認|ヒント|予想所要時間)', raw):
        kind = 'note'
    return f'<p class="{kind}">{inline(parts, styles, keep)}</p>', kind


def illustration(folder, ident, src, nodes, numbers, originals, config):
    info = originals.get(ident, {})
    number = numbers.get(ident, {}).get('number', '')
    compact = config.get('illustrations', {}).get(ident)
    caption = ''
    ids = [ident]
    if compact:
        key = compact['caption_id']
        ids.append(key)
        width = compact['width']
        label = nodes[key]['text']
        caption = '<figcaption>' + escape(label) + '</figcaption>'
    else:
        box = info['box']
        width = min(box[2] - box[0], 413)
        label = info['name']
    path = (folder / src).relative_to(DOCS).as_posix()
    tag = f'<div class="figure-no">{number}</div>' if number else ''
    return (f'<figure class="illustration{" compact" if compact else ""}">{tag}'
            f'<img src="../../../docs/textbook/{escape(path)}" alt="{escape(label)}" '
            f'style="width:{width:.2f}pt">{caption}</figure>'), ids


def chapter_body(chapter, data, slides):
    nodes, figures, order = data
    folder = DOCS / 'chapters' / chapter
    config = json.loads((folder / 'source.json').read_text('utf-8'))
    layout = json.loads((folder / 'source-layout.json').read_text('utf-8'))
    originals = {f['id']: f for f in layout['figures']}
    numbers = figure_numbers(config, layout, nodes, figures, order)
    specs, used = html_components.component_specs(folder, dict(config, native_pages=[]), layout, nodes, figures, order)
    cards = {spec['anchor']: spec for spec in specs}
    exercise = config.get('kind') == 'exercise'
    joins = dict(config.get('pagination', {}).get('paragraph_continuations', []))
    goals = set()
    if exercise:
        _, goals, continuations = exercise_layout.layout_info(nodes, order)
        joins.update(continuations)
        joins.update({'ex02': {'p012-b08': 'p012-b09'}, 'ex06': {'p048-b09': 'p048-b10'},
                      'ex07': {'p064-b11': 'p064-b12'}}.get(chapter, {}))
    if chapter == 'appendix-a':
        joins['p285-b01'] = 'p285-b02'
    if chapter == 'appendix-b':
        joins['p291-b15'] = 'p292-b01'
    if chapter == 'front':
        joins.update({'p011-b05': 'p011-b06', 'p011-b08': 'p011-b09', 'p011-b10': 'p011-b11'})
        title = 'はじめに'
        start = divider(title, '', kind='intro')
        pages = [p for p in order if 9 <= p['source_page'] <= 11]
    else:
        title, label, targets = cover_data(nodes, order)
        start = divider(title, label, targets, 'appendix' if chapter.startswith('appendix') else '')
        pages = [p for p in order[1:] if not (chapter == 'appendix-b' and p['source_page'] == 296)]
    start = start.replace('<section ', f'<section data-part="{chapter}" data-depth="1" ', 1)
    blocks = []
    appendix_section = 0
    together = set()
    covered = set()
    for source in pages:
        entries = source['entries']
        has_slide = any(key in slides for key in entries)
        for i, key in enumerate(entries):
            count = int(nodes.get(key, {}).get('attrs', {}).get('keep-next', 0))
            together.update(entries[i:i + count])
            if key in covered or key in used and key not in cards:
                continue
            ids = [key]
            options = ''
            if key in cards:
                card = cards[key]
                ids = card['consume']
                html = card['html']
            elif chapter == 'appendix-b' and key in ('p292-b05', 'p293-b02', 'p293-b05'):
                if key == 'p292-b05':
                    ids = entries[i:i+7]
                command = '\n'.join(nodes[k]['text'] for k in ids)
                if key in ('p293-b02', 'p293-b05'):
                    command = re.sub(r'\d+', r'<em>\g<0></em>', escape(command))
                else:
                    command = escape(command)
                html = '<pre class="body-block console">' + command + '</pre>'
            elif key in slides:
                html = frame(slides[key], nodes[entries[0]]['text'].strip() != '章の概要')
            elif key in figures:
                html, ids = illustration(folder, key, figures[key], nodes, numbers, originals, config)
            else:
                node = nodes[key]
                if node['text'].strip() == '•':
                    # 元のページ末に残った空の箇条書き記号は本文に印刷しない。
                    covered.add(key)
                    continue
                if key in joins:
                    following = nodes[joins[key]]
                    ids.append(joins[key])
                    node = dict(node, text=node['text'] + following['text'], parts=node['parts'] + following['parts'])
                raw = node['text'].strip()
                major = re.match(r'^(?:演習\s*)?\d+\.\d+\.(\d+\.)?', raw)
                appendix = chapter.startswith('appendix') and node['kind'] == 'heading' and (
                    chapter == 'appendix-b' or key in ('p283-b01', 'p286-b01', 'p288-b02'))
                slide_heading = has_slide and i == 0
                if slide_heading or major and node['kind'] == 'heading' or appendix:
                    depth = 3 if major and major[1] or raw.startswith('【参考】') else 2
                    if appendix:
                        if key in ('p288-b02', 'revision-errors-title'):
                            depth = 3
                            raw = f'{label}.{appendix_section}.1. {raw}'
                        else:
                            appendix_section += 1
                            raw = f'{label}.{appendix_section}. {raw}'
                    kind = 'subsection' if depth == 3 else 'section'
                    if chapter == 'front':
                        kind += ' intro-head'
                    elif raw not in ('章の概要', '章のまとめ'):
                        options += f' data-depth="{depth}"'
                    html = f'<h2 class="{kind}">{escape(heading(raw))}</h2>'
                    options += ' data-keep'
                    if slide_heading or exercise and i == 0 and not node['attrs'].get('stay-on-page'):
                        options += ' data-break'
                elif node['kind'] == 'heading' and key != 'p285-b01' and not raw.startswith(('http:', 'https:')) and not (
                        exercise and (exercise_layout.STEP.match(raw) or raw.startswith('•'))):
                    html = '<h3 class="minor">' + escape(heading(plain_symbols(raw))) + '</h3>'
                    options += ' data-keep'
                else:
                    inner, kind = paragraph(node, layout['styles'], exercise, key in goals)
                    html = f'<div class="body-block {kind}">{inner}</div>'
                    if kind == 'path' or raw in ('【ヒント】', '動作確認', 'ヒント') or raw.endswith(('：', ':')):
                        options += ' data-keep'
                previous = nodes.get(entries[i - 1], {}).get('attrs', {}) if i else {}
                if node['attrs'].get('reference-group') and not previous.get('reference-group'):
                    options += ' data-break'
                if exercise and exercise_layout.STEP.match(raw):
                    if 'data-keep' not in options and i + 1 < len(entries) and not exercise_layout.STEP.match(
                            nodes.get(entries[i + 1], {}).get('text', '')):
                        options += ' data-keep'
                if node['attrs'].get('page-break-before') == 'true' and 'data-break' not in options:
                    options += ' data-break'
            if set(ids) & together and 'data-keep' not in options:
                options += ' data-keep'
            if set(ids) & covered:
                raise ValueError('本文の二重出力 ' + key)
            covered.update(ids)
            options += ' data-ids="' + ' '.join(ids) + '"'
            blocks.append(html.replace('>', options + '>', 1))
    expected = {key for pg in pages for key in pg['entries']}
    if covered != expected:
        raise ValueError(f'{chapter} の出力漏れ・余分なブロック {covered ^ expected}')
    if chapter == 'front':
        blocks.append('<h2 class="section intro-head" data-keep data-break>テキストの構成</h2>')
        blocks.append(frame(slides['structure']))
        blocks.append('<div class="notation" data-break>' + markdown_html(folder / 'notation.md') + '</div>')
    return (start + f'<div class="manuscript" data-part="{chapter}" data-header="{escape(title)}">' +
            '\n'.join(blocks) + '</div>')


def index_html(path, chapters):
    refs = {f'{part}:{key}': f'{part}:{key}' for part, (n, f, _) in chapters.items() for key in (*n, *f)}
    items = []
    for group in read_index(path, refs):
        items.append('<h3 data-keep>' + escape(group['section']) + '</h3>')
        for item in group['entries']:
            items.append('<div class="index-line"><span>' + escape(item['term']) + '</span>'
                         '<span class="leader"></span><span class="targets" data-refs="' +
                         ' '.join(item['pages']) + '"></span></div>')
    return '<div class="index-source">' + ''.join(items) + '</div>'


def book(collection, chapters, meta, slides):
    body = [title_page(meta['title'], meta['code'], meta['subtitle']),
            page('<h2>商標</h2>' + meta['marks'], 'marks'), '<div class="contents-source"></div>']
    body += [chapter_body(k, data, slides) for k, data in chapters.items() if k not in ('ex-front', 'ex-back')]
    if 'index' in collection:
        body.append(index_html(DOCS / 'index.md', chapters))
    body.append(page('<div class="colophon"><div class="row notice"><div>' + escape(meta['title']) + '<br>' +
                     escape(meta['subtitle']).replace(' 演習ガイド', '<br>演習ガイド') + '</div>' + NOTICE + '</div><div class="row publication">' +
                     meta['history'] + PUBLISHER + '</div><div class="row copyright"><div>' + REPLACEMENT +
                     '<br>' + meta['copyright'] + '</div><span>' + escape(meta['code']) + '</span></div></div>', 'back'))
    return document(collection['title'], '\n'.join(body))
