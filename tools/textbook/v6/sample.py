"""Office原本と同じ順番の見本を、教材と共通の書式で作成する。"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from v6.publication import book_credits, slide_credits, slide_trademarks
from v6.template import ASSETS, DOCS, HTML, divider, document, frame, markdown_html, page, read_slides, slide, title_page


def imprint(date, year):
    return dict(title='テキストタイトルサブタイトル', subtitle='', code='TEXT CODE',
                history='<div class="editions"><div><span>' + date +
                        '</span><span>第1版</span><span>発行</span></div></div>',
                copyright=f'© {year} Trainocate Japan, Ltd.')


def entry(label, number, kind):
    return (f'<a class="{kind}" href="#page-{number}"><span>{label}</span>'
            f'<span class="leader"></span><span>{number}</span></a>')


def sample_book(specs, trademarks):
    examples = read_slides(ASSETS / 'sample-book.md')
    pages = [title_page('テキストタイトル', 'TEXT CODE', 'テキストサブタイトル'),
             page('<h2>商標</h2>' + trademarks, 'marks'), '', page('', header='目次', number=4)]
    toc = []

    def add(title, depth=1):
        toc.append(entry(title, len(pages) + 1, f'contents-line depth{depth}'))
        return title

    def body(text=''):
        pages.append(page(text, 'body-page', header, len(pages) + 1))

    def projected(key, title='', style='section'):
        # Wordの埋め込み例はPowerPoint単体よりスライド番号が2小さい。
        label = title or specs[key][0]
        if key:
            number = list(specs).index(key) + 3
            picture = frame(slide(key, *specs[key], number=number), key != 'outline')
        else:
            picture = '<div class="slide-frame ruled placeholder"></div>'
        return f'<h2 class="{style}">{label}</h2>' + picture

    header = add('はじめに')
    pages.append(divider(header, '', kind='intro'))
    body(projected('goals', style='section intro-head') + examples['bullets'][1])
    body(examples['steps'][1])
    for key in ('overview', 'position', 'structure'):
        body(projected(key, style='section intro-head'))
    body('<div class="notation">' + markdown_html(DOCS / 'chapters/front/notation.md') + '</div>')
    body()

    for n in (1, 2):
        header = add(f'第{n}章 章見出し')
        pages.append(divider(header, str(n), ['章の学習目標'] * 2))
        body()
        body(projected('outline', '章の概要') + '<p class="para">索引項目</p>' if n == 1 else projected('', '章の概要'))
        body(projected('topic' if n == 1 else '', add(f'{n}.1. 見出し2', 2)) + (examples['body'][1] if n == 1 else ''))
        body(projected('', add(f'{n}.1.1. 見出し3', 3), 'subsection'))
        body(projected('summary' if n == 1 else '', '章のまとめ'))

    for n in (1, 2):
        header = add(f'演習 {n} 演習見出し')
        pages.append(divider(header, f'L{n}', kind='second-exercise' if n == 2 else ''))
        title = add(f'演習{n}.1. 演習見出し', 2)
        body(f'<h2 class="section">{title}</h2>' + ''.join(
            f'<h2 class="subsection">{add(f"演習{n}.1.{i}. 演習見出し", 3)}</h2>' for i in (1, 2)))

    for letter, title in [('A', '付録の見出し'), ('B', '付録見出し')]:
        header = add(f'付録 {letter} {title}')
        pages.append(divider(header, letter, kind='appendix'))
        header = f'付録 {letter} 付録の見出し{title}'
        if letter == 'A':
            body()
        title = add(f'{letter}.2. 付録見出し1', 2)
        sub = add(f'{letter}.2.1. 付録見出し2', 3)
        body(f'<h2 class="section">{title}</h2><h2 class="subsection">{sub}</h2>')
        if letter == 'B':
            body()
        pages.append(page('', 'blank'))

    pages.append(page(f'<h1 class="page-title">{add("索引")}</h1><div class="index-area"><div><h3>さ</h3>' +
                      entry('索引2', 16, 'index-line') + '</div><div>' + entry('索引項目', 15, 'index-line') +
                      '</div></div>', 'index', number=37))
    pages.append(page('', 'blank'))
    header = add(examples['references'][0])
    ref = '<div>' + examples['references'][1] + '</div>'
    pages.append(page(f'<h1 class="page-title">{header}</h1><div class="bibliography">' +
                      ref * 17 + '</div>', 'references', number=39))
    body()
    pages.append(book_credits(imprint('20XX年XX月01日', '初版の年号')))
    pages[2] = page('<h1 class="page-title">目次</h1>' + ''.join(toc), 'contents', number=3)
    return ''.join(p.replace('<section ', f'<section id="page-{i}" ', 1) for i, p in enumerate(pages, 1))


def build_samples():
    specs = read_slides(ASSETS / 'sample.md')
    marks = markdown_html(ASSETS / 'trademarks.md')
    specs['trademarks'] = ('', slide_trademarks(), 'trademarks')
    specs['credits'] = ('', slide_credits(imprint('2026年XX月XX日', '20XX')), 'credits')
    slides = ''.join(slide(key, *spec, number=i) for i, (key, spec) in enumerate(specs.items(), 5))
    HTML.mkdir(parents=True, exist_ok=True)
    (HTML / 'sample-slides.html').write_text(
        document('投影用テンプレート v6.0.1', slides, deck=True, sample=True), 'utf-8')
    (HTML / 'sample-book.html').write_text(
        document('冊子用テンプレート v6.0.1', sample_book(specs, marks), sample=True), 'utf-8')


if __name__ == '__main__':
    build_samples()
