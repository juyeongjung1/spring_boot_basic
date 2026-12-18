"""各章のMarkdownを、A4に組む前の本文・図・見出しへ変換する。"""
from html import escape
import json
import re

import exercise_layout
import html_components
from book_index import read_index
from build import pagination_options, plain_symbols, typographic_parts
from code_geometry import FILE_LABEL
from figure_numbers import figure_numbers
from links import URL
from .publication import book_credits, cover_data, heading
from .template import DOCS, divider, document, frame, page, title_page, markdown_html


def inline(parts, layout, keep=False):
    # PDF原本で折り返された箇所だけをつなぎ、明示改行と段落境界は残す。
    runs = []
    parts = typographic_parts(parts, keep_lines=True)
    for i, (value, style) in enumerate(parts):
        if value.startswith('\n'):
            if keep or value == '\n\n':
                runs.append(('\n', None))
            elif runs:
                # Spring と Framework など、行をまたぐ英単語の境界を残す。
                before = runs[-1][0][-1:]
                after = parts[i + 1][0][:1] if i + 1 < len(parts) else ''
                if before == ':' or re.fullmatch(r'[A-Za-z0-9,][A-Za-z0-9]', before + after):
                    runs.append((' ', None))
        else:
            runs.append((plain_symbols(value).replace('\uf0df', '←'), style))

    # リンクの途中で色や太さが変わっても、末尾までを一つの移動先にする。
    links = {}
    for match in URL.finditer(''.join(t for t, _ in runs)):
        url = match[0].rstrip(').,;')
        links[match.start()] = f'<a href="{escape(url)}">'
        links[match.start() + len(url)] = '</a>'
    html = []
    pos = 0
    for text, style in runs:
        end = pos + len(text)
        for cut in sorted(k for k in links if pos <= k < end):
            if cut > pos:
                html.append(html_components.meaning_span(text[:cut-pos], style, layout))
            html.append(links[cut])
            text = text[cut-pos:]
            pos = cut
        html.append('<br>' if text == '\n' else html_components.meaning_span(text, style, layout))
        pos = end
    return ''.join(html) + links.get(pos, '')


def items(parts, layout, exercise, goal=False, keep=False):
    result = []
    for marker, values in exercise_layout.items(parts, keep_lines=True):
        label, depth = exercise_layout.list_label(marker, goal) if exercise else (plain_symbols(marker), 0)
        number = escape(label)
        if not exercise and marker and marker[0].isdigit():
            number = html_components.meaning_span(label, parts[0][1], layout)
        # 演習の記号をダッシュにそろえても、注意書きの先頭記号には原稿の色を残す。
        color = ''
        if exercise and marker == parts[0][0].strip():
            ink = layout['styles'].get(parts[0][1], {}).get('color')
            if ink and ink != '#000000':
                color = f' style="color:{ink}"'
        result.append(f'<p class="item level-{depth}"><span class="mark"{color}>{number}</span>'
                      f'{inline(values, layout, keep)}</p>')
    return ''.join(result)


def paragraph(node, layout, exercise, goal):
    parts, raw = node['parts'], node['text'].strip()
    keep = node['attrs'].get('keep-lines') == 'true' or bool(re.search(r'\n(?:・|https?://)', raw))
    if node['attrs'].get('exercise-warning') == 'true':
        label, message = raw.split('　', 1)
        return f'<div class="warning"><span>{label}</span><span>{escape(message)}</span></div>'
    if exercise and (step := exercise_layout.STEP.match(raw)):
        text = escape(raw[step.end():]).replace('\n', '<br>' if keep else '')
        return f'<h3 class="instruction"><span>{step[0].strip()}</span>{text}</h3>'
    if exercise and exercise_layout.CHECK.match(raw):
        first, rest = exercise_layout.first_line(parts)
        if marker := exercise_layout.ITEM.match(raw):
            first = exercise_layout.trim_prefix(first, marker.end())
        return (f'<div class="check"><p>{inline(first, layout)}</p>'
                + (items(rest, layout, exercise, keep=keep) if rest else '') + '</div>')
    if exercise_layout.ITEM.match(raw):
        rows = items(parts, layout, exercise, goal, keep)
        return rows if rows.count('<p ') == 1 else f'<div class="items">{rows}</div>'
    cls = 'para'
    if FILE_LABEL.fullmatch(raw):
        cls = 'path'
    elif keep or re.match(r'^(?:※|【|https?://|問題\d|演習\d+\.|[①-⑳]|＜|・)', raw):
        cls = 'note'
    return f'<p class="{cls}">{inline(parts, layout, keep)}</p>'


def hint(keys, nodes, layout, consumed):
    _, rest = exercise_layout.first_line(nodes[keys[0]]['parts'])
    rows = [items(rest, layout, True)] if rest else []
    ids = [keys[0]]
    for key in keys[1:]:
        node = nodes.get(key)
        if key in consumed or not node or node['kind'] != 'paragraph':
            break
        raw = node['text'].strip()
        if any(p.match(raw) for p in (exercise_layout.STEP, exercise_layout.CHECK, exercise_layout.HINT)):
            break
        ids.append(key)
        rows.append(paragraph(node, layout, True, False))
    return '<aside><h4>ヒント</h4>' + ''.join(rows) + '</aside>', ids


def illustration(folder, ident, src, nodes, numbers, originals, config, scales):
    info = originals.get(ident, {})
    number = numbers.get(ident, {}).get('number', '')
    compact = config.get('illustrations', {}).get(ident)
    caption = ''
    offset = 0
    ids = [ident]
    if compact:
        key = compact['caption_id']
        ids.append(key)
        width = compact['width']
        label = nodes[key]['text']
        caption = '<figcaption>' + escape(label) + '</figcaption>'
    else:
        box = info['box']
        width = (box[2] - box[0]) * scales.get(ident, 1)
        offset = box[0] - 85.104
        label = info['name']
        if width + 13 > 450:
            offset = (425.2 - width) / 2
    path = (folder / src).relative_to(DOCS).as_posix()
    tag = f'<div class="figure-no">{number}</div>' if number else ''
    return (f'<figure style="margin-left:{offset - 6:.2f}pt">{tag}'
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
    boundaries, pairs, scales = pagination_options(config, layout, nodes, figures, order)
    spacing = config.get('typography', {}).get('minor_heading_extra_space', {})
    if isinstance(spacing, list):
        spacing = dict.fromkeys(spacing, 18)
    joins = dict(pairs)
    goals = set()
    if exercise:
        _, goals, continuations = exercise_layout.layout_info(nodes, order)
        joins.update(continuations)
        joins.update({'ex02': {'p012-b08': 'p012-b09'}, 'ex06': {'p048-b09': 'p048-b10'},
                      'ex07': {'p064-b11': 'p064-b12'}}.get(chapter, {}))
    # PDFでは見出しの末尾だけが別の本文ブロックに入っている箇所。
    if chapter == '03':
        joins['p101-b02'] = 'p101-b03'
    if chapter == '06':
        joins['p212-b04'] = 'p212-b05'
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
        boundary = boundaries.get(source['source_page'])
        if chapter.startswith('appendix') and source is pages[-1]:
            boundary = 'continued-prose'
        first = len(blocks)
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
                width = card['width']
                offset = (425.2 - width) / 2 if width > 450 else card['offset']
                # form_sample2.html は深い字下げで閉じタグだけが次頁へ出るため、左右に約5ptずつ広げる。
                if 'p277-b06' in ids or 'p278-b01' in ids:
                    width = 446
                    offset = (425.2 - width) / 2
                style = f'width:{width:.3f}pt;margin-left:{offset:.3f}pt'
                html = card['html'].replace('<section ', f'<section style="{style}" ', 1)
            elif chapter == 'appendix-b' and key in ('p292-b05', 'p293-b02', 'p293-b05'):
                if key == 'p292-b05':
                    ids = entries[i:i+7]
                command = '\n'.join(inline(nodes[k]['parts'], layout, keep=True) for k in ids)
                html = '<pre class="body-block console">' + command + '</pre>'
            elif key in slides:
                html = frame(slides[key], nodes[entries[0]]['text'].strip() != '章の概要')
            elif key in figures:
                html, ids = illustration(folder, key, figures[key], nodes, numbers, originals, config, scales)
            else:
                node = nodes[key]
                if node['text'].strip() == '•':
                    # 元のページ末に残った空の箇条書き記号は本文に印刷しない。
                    covered.add(key)
                    continue
                if key in joins:
                    following = nodes[joins[key]]
                    ids.append(joins[key])
                    parts = node['parts']
                    if chapter == 'front':
                        parts = parts + [('\n', None)]
                        node = dict(node, attrs={'keep-lines': 'true'})
                    node = dict(node, text=node['text'] + following['text'], parts=parts + following['parts'])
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
                    if slide_heading or boundary and not node['attrs'].get('stay-on-page'):
                        options += ' data-break'
                elif exercise and exercise_layout.HINT.match(raw):
                    html, ids = hint(entries[i:], nodes, layout, used)
                elif node['kind'] == 'heading' and key != 'p285-b01' and not raw.startswith(('http:', 'https:')) and not (
                        exercise and (exercise_layout.STEP.match(raw) or raw.startswith('•'))):
                    margin = f' style="--extra:{spacing[key]}pt"' if key in spacing else ''
                    html = f'<h3 class="minor"{margin}>' + inline(node['parts'], layout) + '</h3>'
                    options += ' data-keep'
                else:
                    html = paragraph(node, layout, exercise, key in goals)
                    if FILE_LABEL.fullmatch(raw) or raw == '動作確認' or raw.endswith(('：', ':')):
                        options += ' data-keep'
                # 作業指示だけが前ページの末尾に残らないよう、すぐ後の画面例を伴わせる。
                following = i + len(ids)
                if following < len(entries) and entries[following] in originals and 'data-keep' not in options:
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
            if len(blocks) == first and 'data-break' not in options:
                if not boundary:
                    options += ' data-break'
                elif boundary == 'short-minor-heading':
                    options += ' data-half'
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
    kind = 'manuscript exercise' if exercise else 'manuscript'
    return (start + f'<div class="{kind}" data-part="{chapter}" data-header="{escape(title)}">' +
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
    body.append(book_credits(meta))
    return document(collection['title'], '\n'.join(body))
