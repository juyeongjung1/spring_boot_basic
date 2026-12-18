"""冊子と投影で共用する原稿。章名・目標・版情報は本文から取得する。"""
from collections import Counter
from html import escape, unescape
import re
from xml.etree import ElementTree
from zipfile import ZipFile

from .template import ASSETS, DOCS, document, markdown_html, page, read_slides, slide


def heading(text):
    text = ' '.join(text.split())
    text = re.sub(r'(?<=[A-Za-z0-9]) (?=[ぁ-龯])|(?<=[ぁ-龯]) (?=[A-Za-z0-9])', '', text)
    text = re.sub(r'^(第\d+章)\s*', r'\1 ', text)
    return re.sub(r'^(演習|付録)([0-9A-Z]+)(?![.\d])\s*', r'\1 \2 ', text)


def cover_data(nodes, order):
    entries = order[0]['entries']
    label, title = (heading(nodes[k]['text']) for k in entries[:2])
    if title.startswith('演習'):
        label = 'L' + label
    goals = []
    for key in entries[3:]:
        text = nodes[key]['text'].strip()
        if text.startswith(('◼', '■')):
            goals.append(text[1:].strip())
        else:
            goals[-1] += text
    return title, label, [heading(text) for text in goals]


def metadata(front, back):
    nodes, _, pages = front
    title, code, *subtitle = [nodes[k]['text'] for k in pages[0]['entries']]
    subtitle = ' '.join(subtitle).replace('~', '～')
    trademarks = markdown_html(ASSETS / 'trademarks.md')

    nodes, _, pages = back
    raw = ''.join(nodes[key]['text'] for key in pages[-1]['entries'])
    editions = re.findall(r'(\d{4}年\d+月\d+日)(第\d+版)(発行|改訂)', re.sub(r'\s+', '', raw))
    if not editions or code not in raw:
        raise ValueError('表紙と奥付のテキストコード・版情報を確認してください')
    history = '<div class="editions">' + ''.join(
        f'<div><span>{date}</span><span>{number}</span><span>{action}</span></div>'
        for date, number, action in editions) + '</div>'
    year = editions[0][0][:4]
    return dict(title=title, code=code, subtitle=subtitle, marks=trademarks, history=history,
                copyright=f'© {year} Trainocate Japan, Ltd.')


NOTICE = ('<div><strong><u>無断複写・複製の禁止</u></strong><br>本書は著作権法上の保護を受けています。<br>'
          '本書の全部または一部を無断で複写複製することは禁じられています。</div>')
PUBLISHER = ('<div class="publisher"><span class="author">著　 者<br>発行者</span>トレノケート株式会社'
             '<div class="address">〒 163-6027<br>東京都新宿区西新宿6丁目8番1号<br>'
             '住友不動産新宿オークタワー 27階<br>電話 03-3347-9686</div>'
             '<a class="web" href="https://www.trainocate.co.jp/">https://www.trainocate.co.jp/</a></div>')
REPLACEMENT = '落丁本、乱丁本はお取り替えいたします。'


def slide_trademarks():
    return '<h3>商標</h3>' + markdown_html(ASSETS / 'slide-trademarks.md')


def slide_credits(meta):
    publisher = PUBLISHER.replace('号<br>住友', '号 住友').replace(' 27階', ' ２７階')
    return ('<div class="columns"><div class="column">' + meta['history'] + '</div>'
            '<div class="column wide">' + NOTICE + publisher + '</div></div>'
            f'<p class="copyright">{REPLACEMENT}<br>{meta["copyright"]}</p>')


def book_credits(meta):
    return page('<div class="colophon"><div class="row notice"><div>' + escape(meta['title']) + '<br>' +
                escape(meta['subtitle']).replace(' 演習ガイド', '<br>演習ガイド') + '</div>' + NOTICE + '</div><div class="row publication">' +
                meta['history'] + PUBLISHER + '</div><div class="row copyright"><div>' + REPLACEMENT +
                '<br>' + meta['copyright'] + '</div><span>' + escape(meta['code']) + '</span></div></div>', 'back')


# 元図を保存し、現行版で確認済みの訂正だけを照合時に反映する。
# スライドIDごとに、XMLの段落番号（0始まり・空段落を含む）、旧表記、新表記の順。
SLIDE_CORRECTIONS = {
    'p103-f38': [(38, 'CountBy[フィールド名] [条件]', 'countBy[フィールド名][条件]')],
    'p142-f07': [
        (16, '※@SessionAttributes(“[modelのスコープ名]”)で　　modelに格納したデータをSessionデータに昇格させる、より簡潔な書き方もある',
         '※@SessionAttributes("userData")で、Modelの属性をセッションに保持する方法もある'),
        (17, '/login3', '/login2'),
        (18, 'HttpSession session)', 'HttpSession session) {'),
        (19, '～～～～省略～～～～', 'User user = userRepo.findByEmpIdAndPassword(userForm.getEmpId(), userForm.getPassword());'),
        (20, 'User userData = userRepo.findById(userForm.getEmpId()).get();', 'if (user == null) { return "redirect:/2"; }'),
        (21, 'session.setAttribute("userData", userData);', 'session.setAttribute("userData", user); return "main_page_session"; }'),
    ],
    'p225-f16': [(1, 'フィール名', 'フィールド名')],
    'p245-f05': [
        (0, 'Bootstap', 'Bootstrap'),
        (8, 'bootstrap@5.3.0', 'bootstrap@5.3.8'),
        (13, '<!–', '<!--'),
        (14, 'bootstrap@5.3.0', 'bootstrap@5.3.8'),
        (17, '<!–', '<!--'),
    ],
    'p272-f27': [(22, 'form-control', 'form-select')],
}


def verify_slide(ch, key, title, content, corrections=()):
    """図形の配置を変えても、訂正後の各段落と全ての文字を残す。"""
    path = DOCS / 'chapters' / ch / 'assets' / (key + '.sldx')
    with ZipFile(path) as package:
        root = ElementTree.fromstring(package.read('ppt/slides/slide1.xml'))
    paragraphs = [''.join(t.text or '' for t in p.findall('.//{*}t')) for p in root.findall('.//{*}p')]
    for i, old, new in corrections:
        if old not in paragraphs[i]:
            raise ValueError(f'{key} の訂正元が旧版と異なります　{old}')
        paragraphs[i] = paragraphs[i].replace(old, new, 1)
    original = ''.join(''.join(paragraphs).split())
    restored = ''.join(unescape(re.sub(r'<[^>]+>', '', title + content)).split())
    if Counter(original) != Counter(restored) or any(''.join(p.split()) not in restored for p in paragraphs):
        raise ValueError(f'{key} の文言が旧版と異なります')


def make_deck(chapters, meta):
    source = read_slides(DOCS / 'slides.md')
    embedded = {}
    slides = []

    def add(key, title, content, kind=''):
        html = slide(key, title, content, kind, len(slides) + 1)
        slides.append(html)
        return html

    add('cover', escape(meta['title']), f'<p>{escape(meta["code"])}</p><p>{escape(meta["subtitle"])}</p>', 'cover')
    add('trademarks', '', slide_trademarks(), 'trademarks')
    add('intro', 'はじめに', '<ul><li>コースの目標</li><li>コースの概要</li><li>コースの位置付け</li><li>テキストの構成</li></ul>')
    for chapter, (nodes, figures, order) in chapters.items():
        if chapter.isdecimal():
            title, _, goals = cover_data(nodes, order)
            content = '<p>章の目標</p><ul>' + ''.join('<li>' + escape(g) + '</li>' for g in goals) + '</ul>'
            add('chapter-' + chapter, escape(title), content, 'chapter')
        for key in figures:
            if key not in source:
                continue
            title, body, kind = source.pop(key)
            verify_slide(chapter, key, title, body, SLIDE_CORRECTIONS.get(key, ()))
            if not body:
                raise ValueError('スライド本文がありません ' + key)
            embedded[key] = add(key, title, body, kind)
        if chapter == 'front':
            embedded['structure'] = add('structure', *source.pop('structure'))
    originals = {f.stem for f in (DOCS / 'chapters').glob('*/assets/*.sldx')}
    originals.add('structure')
    if source or originals != embedded.keys():
        raise ValueError(f'スライドと図版の対応が不正です {source.keys()} / {originals ^ embedded.keys()}')
    add('credits', '', slide_credits(meta), 'credits')
    add('closing', '', '', 'closing')
    return document(meta['title'], ''.join(slides), deck=True), embedded
