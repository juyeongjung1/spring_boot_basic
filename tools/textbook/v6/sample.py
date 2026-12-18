"""WordとPowerPointで書き出した見本と同じ文字列で寸法を比較する。"""
from template import ASSETS, HTML, divider, document, frame, page, read_slides, slide, title_page


def build_samples():
    specs = read_slides(ASSETS / 'sample.md')
    slides = {key: slide(key, *spec, number=i) for i, (key, spec) in
              zip((5, 7, 8, 12, 13, 15, 20), specs.items(), strict=True)}
    HTML.mkdir(parents=True, exist_ok=True)
    (HTML / 'sample-slides.html').write_text(
        document('投影用テンプレート v6.0.1', ''.join(slides.values()), True), 'utf-8')
    pages = [
        title_page('テキストタイトル', 'TEXT CODE', 'テキストサブタイトル'),
        divider('はじめに', '', kind='intro'),
        page('<h2 class="section intro-head">コースの目標</h2>' +
             frame(slide('goals', *specs['goals'], number=6)) +
             '<p class="para">箇条書きの例</p><p class="bullet">箇条書き1</p>'
             '<p class="bullet">箇条書きで1行を超える文が正しくインデントされるかどうかを確かめる必要があるので、長く書く</p>'
             '<p class="continuation">段落番号継続行</p>', header='はじめに', number=6),
        divider('第1章 章見出し', '1', ['章の学習目標', '章の学習目標']),
        page('<h2 class="section">章の概要</h2>' +
             frame(slide('outline', *specs['outline'], number=11), False) +
             '<p class="para">索引項目</p>', header='第1章 章見出し', number=15),
        divider('演習 1 演習見出し', 'L1'),
        divider('付録 A 付録の見出し', 'A', kind='appendix')
    ]
    (HTML / 'sample-book.html').write_text(document('冊子用テンプレート v6.0.1', ''.join(pages)), 'utf-8')


if __name__ == '__main__':
    build_samples()
