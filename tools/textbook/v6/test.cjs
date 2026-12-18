// 生成済みのHTMLをファイルから開き、配布時の操作と相互参照を確認する。
const assert = require('node:assert/strict');
const { before, after, test } = require('node:test');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

let browser;
before(async () => { browser = await chromium.launch({ channel: 'msedge' }); });
after(async () => { await browser?.close(); });

async function open(name) {
  const page = await browser.newPage({ offline: true });
  const file = path.resolve(__dirname, '../../../output/html/v6.0.1', name + '.html');
  await page.goto(pathToFileURL(file).href, { timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  assert.deepEqual(await page.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.alt)), []);
  return page;
}

test('見本の17枚と41ページがOfficeの表示順と一致し、各目次が該当ページを指す', async () => {
  const [slides, book] = await Promise.all([open('sample-slides'), open('sample-book')]);
  assert.equal(await slides.locator('.slide').count(), 17);
  assert.equal(await slides.locator('.slide').nth(9).getAttribute('id'), 'slide-topic');
  assert.equal(await slides.locator('.icons img').count(), 8);
  assert.equal(await book.locator('.paper').count(), 41);
  assert.equal(await book.locator('.bibliography > div').count(), 17);
  const links = await book.locator('.contents-line').evaluateAll(rows => rows.map(a => [
    a.firstElementChild.textContent, document.querySelector(a.hash).querySelector('main').textContent
  ]));
  assert.equal(links.length, 23);
  for (const [label, content] of links) assert.ok(content.includes(label), label);
  await Promise.all([slides.close(), book.close()]);
});

test('画面サイズとキー操作を変えても16:9のスライドを1枚だけ表示する', async () => {
  const page = await open('slides');
  const slides = page.locator('.slide');
  assert.equal(await slides.count(), 78);
  for (const [width, height] of [[1920, 1080], [1024, 768], [390, 844]]) {
    await page.setViewportSize({ width, height });
    await page.waitForFunction(() => Math.abs(document.querySelector('.current').getBoundingClientRect().width -
      Math.min(innerWidth, innerHeight * 16 / 9)) < .1);
    const box = await page.locator('.current').boundingBox();
    assert.ok(Math.abs(box.width / box.height - 16 / 9) < .001);
    assert.ok(Math.abs(2 * box.x + box.width - width) < .1 && Math.abs(2 * box.y + box.height - height) < .1);
  }
  for (const [key, i] of [['ArrowLeft', 0], ['ArrowRight', 1], ['PageDown', 2], ['Space', 3],
                          ['PageUp', 2], ['End', 77], ['ArrowRight', 77], ['Home', 0]]) {
    await page.keyboard.press(key);
    assert.equal(await page.locator('.slide:visible').count(), 1);
    assert.ok(await slides.nth(i).isVisible(), key);
    assert.equal(new URL(page.url()).hash, '#' + await slides.nth(i).getAttribute('id'));
  }
  await page.close();
});

test('原本65枚とテキストの構成を冊子と投影で共有し、各章の概要とまとめを一致させる', async () => {
  const [deck, book] = await Promise.all([open('slides'), open('textbook')]);
  const getSlides = page => page.locator('.slide').evaluateAll(items => items.map(s => ({
    id: s.id, text: s.textContent.replace(/\s+/g, ''), title: s.querySelector('h2')?.textContent,
    agenda: s.querySelector('ol')?.textContent, images: [...s.querySelectorAll('img')].map(i => i.alt)
  })));
  const [projected, embedded] = await Promise.all([getSlides(deck), getSlides(book)]);
  assert.equal(embedded.length, 66);
  assert.deepEqual(embedded, projected.filter(s => s.id.startsWith('slide-p') || s.id === 'slide-structure'));
  const lists = title => projected.filter(s => s.title === title).map(s => s.agenda);
  assert.equal(lists('章の概要').length, 7);
  assert.ok(lists('章の概要').every(Boolean));
  assert.deepEqual(lists('章の概要'), lists('章のまとめ'));
  assert.equal(await book.locator('.index-line').count(), 219);
  await checkExamples(book);
  assert.match(await book.locator('[data-ids="p033-b03"]').innerText(), /Spring Framework/);
  assert.match(await book.locator('[data-ids="p194-b02"]').innerText(), /Spring Data JPA/);
  assert.equal(await book.locator('[data-ids="p101-b12"]').textContent(), '例：findByNameOrPriceAndId');
  assert.match(await book.locator('[data-ids="p103-b04"]').textContent(), /普通のSELECT文とは/);
  const controls = book.locator('#slide-p272-f27 tbody tr');
  assert.equal(await controls.filter({ hasText: 'テキスト・パスワード' }).locator('td:last-child').textContent(), 'form-control');
  assert.equal(await controls.filter({ hasText: 'セレクトメニュー' }).locator('td:last-child').textContent(), 'form-select');
  // 投影時と同じ1280pxの幅で改行・字間を確定し、その後に冊子へ配置する。
  await Promise.all([deck, book].map(page => page.emulateMedia({ media: 'print' })));
  const geometry = page => page.locator('.slide[id^="slide-p"]').evaluateAll(slides =>
    slides.map(s => {
      const frame = s.getBoundingClientRect();
      const zoom = frame.width / 1280;
      return [...s.querySelectorAll('h2, .content *')].flatMap(el => {
        const box = el.getBoundingClientRect();
        return [(box.x - frame.x) / zoom, (box.y - frame.y) / zoom, box.width / zoom, box.height / zoom];
      });
    }));
  const [screen, paper] = await Promise.all([geometry(deck), geometry(book)]);
  assert.equal(screen.length, 65);
  assert.equal(paper.length, 65);
  const originals = embedded.filter(s => s.id.startsWith('slide-p'));
  paper.forEach((boxes, i) => {
    assert.equal(boxes.length, screen[i].length, originals[i].id);
    assert.ok(boxes.every((v, j) => Math.abs(v - screen[i][j]) < 1), originals[i].id);
  });
  await Promise.all([deck.close(), book.close()]);
});

for (const name of ['textbook', 'exercise']) {
  test(name + ' の扉・奥付・ノンブル・目次・索引からの移動を確認する', async () => {
    const page = await open(name);
    const errors = await page.evaluate(() => {
      const errors = [];
      const pages = [...document.querySelectorAll('.paper')];
      pages.forEach((p, index) => {
        const number = index + 1;
        const footer = p.querySelector(':scope > footer');
        if (p.id !== 'page-' + number || footer && Number(footer.textContent) !== number) errors.push(p.id);
        if (p.matches('.divider') && number % 2 === 0) errors.push(p.id);
        if (p.querySelector('main > [data-keep]:last-child, main > aside:first-child')) errors.push(p.id);
        if (p.querySelector('.code-card:not([data-ids]) .code-row:only-child')) errors.push(p.id + ' コードの続きが1行');
      });
      if (!pages.at(-1).matches('.back') || pages.length % 2) errors.push('奥付');
      for (const a of document.querySelectorAll('a[href^="#page-"]')) {
        const n = Number(a.lastElementChild?.textContent || a.textContent);
        if (pages[n - 1]?.id !== a.hash.slice(1)) errors.push(a.textContent);
      }
      if (document.querySelector('.body-page.exercise')) {
        const hint = document.querySelector('.body-page[data-part="ex06"] aside');
        if (!hint?.querySelector('h4') || !hint.querySelector('.item')) errors.push('演習のヒント');
        for (const id of ['p026-b05', 'p033-b03', 'p033-b13', 'p034-b05']) {
          const mark = document.querySelector('[data-ids="' + id + '"] .mark');
          const color = id === 'p034-b05' ? 'rgb(0, 0, 0)' : 'rgb(255, 0, 0)';
          if (!mark || getComputedStyle(mark).color !== color) errors.push(id + ' の記号色');
        }
        const warning = document.querySelector('.warning');
        if (!warning || getComputedStyle(warning).color !== 'rgb(255, 0, 0)' ||
            !warning.closest('main').querySelector('[data-ids="p031-b01"]')) errors.push('演習4.1の注意');
      }
      return errors;
    });
    assert.deepEqual(errors, []);
    const first = page.locator('.contents-line').first();
    const hash = await first.getAttribute('href');
    await first.click();
    await page.waitForURL('**/' + name + '.html' + hash);
    assert.ok(Math.abs((await page.locator(hash).boundingBox()).y) <= 1);
    await page.close();
  });
}

test('代表ページは旧図1枚につき投影1枚で、紙面にも同じ内容を載せる', async () => {
  const [deck, book] = await Promise.all([open('review-slides'), open('review-book')]);
  const extract = page => page.locator('.slide').evaluateAll(items => items.map(el => [
    el.id, el.textContent, Number(el.querySelector('.folio').textContent)
  ]));
  const [projected, printed] = await Promise.all([extract(deck), extract(book)]);
  assert.deepEqual(projected.map(s => s[2]), [4, 6, 10, 19, 34, 36, 40]);
  assert.deepEqual(projected, printed);
  assert.equal(await book.locator('.paper').count(), 15);
  assert.equal(await book.locator('#slide-p103-f38 tbody tr').count(), 9);
  for (const [id] of projected) {
    const box = await deck.locator('.current').boundingBox();
    assert.ok(Math.abs(box.width / box.height - 16 / 9) < .001);
    assert.equal(await deck.locator('.current').getAttribute('id'), id);
    await deck.keyboard.press('ArrowRight');
  }
  await Promise.all([deck.close(), book.close()]);
});

async function checkExamples(book) {
  const sql = book.locator('[data-ids="p011-b08 p011-b09"]');
  assert.match(await sql.innerText(), /「データベース入門」を受講しているか、\nSQL\(SELECT\/INSERT\/UPDATE\/DELETE\)/);
  const style = (selector, prop = 'color') =>
    book.locator(selector).first().evaluate((el, prop) => getComputedStyle(el)[prop], prop);
  assert.equal(await style('[data-ids^="p011-b08"]', 'textAlign'), 'left');
  const y = async key => (await book.locator('[data-ids="' + key + '"]').boundingBox()).y;
  assert.ok(Math.abs(await y('p126-b05') - await y('p126-b04') - 32) < .1);
  assert.equal(await style('[data-ids="p097-b06"] .source-style'), 'rgb(255, 0, 0)');
  assert.equal(await style('.definition', 'outlineColor'), 'rgb(255, 0, 0)');
  assert.equal(await style('.invocation', 'outlineStyle'), 'solid');
  assert.equal(await style('.code-card .annotation'), 'rgb(198, 40, 40)');
  assert.equal(await style('.code-card .comment'), 'rgb(0, 128, 0)');
  assert.equal(await style('.code-card .thymeleaf'), 'rgb(124, 58, 237)');
  assert.equal(await book.locator('[data-ids^="p156-b02"] .line-number').count(), 26);
  assert.equal(await book.locator('[data-ids^="p145-b06"] .line-number').count(), 7);
  assert.deepEqual(await book.locator('[data-ids^="p110-b04"] .line-label').allTextContents(), ['6～7行目', '8～9行目', '10行目']);
}

test('代表ページの受講条件、Serviceの段落間隔、赤字、行番号と構文色を維持する', async () => {
  const book = await open('review-book');
  await checkExamples(book);
  await book.close();
});

test('比較画面から全見本、3版の画像、改ページ前後を確認できる', async () => {
  const page = await open('review');
  await page.selectOption('#mode', '012');
  const items = await page.locator('#item option').count();
  assert.equal(items, 22);
  for (let i = 0; i < items; i++) {
    await page.selectOption('#item', { index: i });
    assert.equal(await page.locator('main img').count(), 3);
    await page.evaluate(() => Promise.all([...document.images].map(img => img.decode())));
  }
  await page.selectOption('#item', 'book-101');
  await page.click('figcaption button');
  assert.match(await page.locator('figcaption').nth(1).innerText(), /102ページ/);
  await page.close();
});
