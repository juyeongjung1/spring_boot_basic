"""v6.0.1 のスライドと、冊子で共用するマークアップ。"""
import base64
from html import escape
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DOCS = ROOT / 'docs/textbook'
ASSETS = DOCS / 'templates/v6.0.1'
HTML = ROOT / 'output/html/v6.0.1'
PDF = ROOT / 'output/pdf/v6.0.1'


def data_url(path):
    mime = 'svg+xml' if path.suffix == '.svg' else 'png'
    return 'data:image/' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode()


def document(title, body, deck=False, sample=False, review=False):
    css = (HERE / 'slides.css').read_text('utf-8')
    for name in ('corner.png', 'rule.png'):
        css = css.replace(f'url({name})', f'url({data_url(ASSETS / name)})')
    script = ''
    if deck:
        script = '<script>' + (HERE / 'deck.js').read_text('utf-8') + '</script>'
    else:
        css += (HERE / 'book.css').read_text('utf-8')
        if not sample:
            css += (HERE.parent / 'components.css').read_text('utf-8') + (HERE / 'review-book.css').read_text('utf-8')
        if not review:
            css += (HERE / 'body.css').read_text('utf-8')
    if not sample:
        css += (HERE / 'review-slides.css').read_text('utf-8')
        if not review:
            css += (HERE / 'course.css').read_text('utf-8')
    if sample:
        css += (HERE / 'sample.css').read_text('utf-8')
    return ('<!doctype html>\n<html lang="ja"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)}</title><style>{css}</style>\n'
            f'<body class="{"deck" if deck else "book"}">{body}{script}</body></html>\n')


def markdown_html(path):
    return subprocess.run([
        'pandoc', str(path), '-f', 'markdown-smart-implicit_figures-raw_html-raw_tex-tex_math_dollars',
        '-t', 'html5', '--wrap=none', '--syntax-highlighting=none'
    ], check=True, stdout=subprocess.PIPE, encoding='utf-8').stdout


def read_slides(path):
    """Markdownの見出しIDを図版IDとして使い、コード内の記号はPandocに任せる。"""
    html = markdown_html(path)
    slides = {}
    for section in re.split(r'(?=^<h2 )', html, flags=re.M):
        if not section.strip():
            continue
        heading = re.match(r'<h2(?: class="([^"]+)")? id="([^"]+)">(.+)</h2>', section)
        if not heading or heading[2] in slides:
            raise ValueError('スライドの見出しまたはIDを確認してください ' + section[:90])
        content = section[heading.end():].strip()
        content = re.sub(r'src="([^"]+)"', lambda m: 'src="' + data_url(path.parent / m[1]) + '"', content)
        slides[heading[2]] = (heading[3], content, heading[1] or '')
    return slides


def slide(ident, title, content, kind='', number=None):
    if kind == 'blank':
        return f'<article class="slide blank" id="slide-{ident}"><div class="content"></div></article>\n'
    logo = '' if kind in ('credits', 'trademarks') else '<img class="logo" alt="TRAINOCATE" src="' + data_url(ASSETS / 'logo.svg') + '">'
    heading = '' if kind in ('credits', 'trademarks', 'closing') else f'<h2>{title}</h2>'
    folio = f'<span class="folio">{number}</span>' if number and not kind else ''
    return (f'<article class="slide {kind}" id="slide-{ident}">{logo}{heading}'
            f'<div class="content">{content}</div>{folio}</article>\n')


def page(body, kind='', header='', number=None):
    head = f'<header>{escape(header)}</header>' if header else ''
    foot = f'<footer>{number}</footer>' if number else ''
    return f'<section class="paper {kind}">{head}<main>{body}</main>{foot}</section>\n'


def title_page(title, code, subtitle):
    return page(f'<h1 class="title-line">{escape(title)}</h1><div class="book-code">{escape(code)}</div>'
                f'<div class="subtitle">{escape(subtitle)}</div>', 'title')


def divider(title, label, goals=(), kind=''):
    body = f'<div class="chapter-no">{label}</div><h1 class="title-line">{escape(title)}</h1>'
    if goals:
        body += '<div class="goals"><h2>章の目標</h2><ul>' + ''.join(
            '<li>' + escape(text) + '</li>' for text in goals) + '</ul></div>'
    return page(body, 'divider ' + kind)


def frame(html, ruled=True):
    return '<div class="slide-frame' + (' ruled' if ruled else '') + '"><div class="slide-viewport">' + html + '</div></div>'
