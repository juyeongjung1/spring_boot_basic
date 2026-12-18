// A4 は冊子の組版後、投影版は全スライドを印刷メディアで検査する。
const { chromium } = require('playwright');
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

async function print(source, target, output) {
  const browser = await chromium.launch({ channel: 'msedge' });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
    await page.emulateMedia({ media: 'print' });
    await page.goto(pathToFileURL(path.resolve(source)).href, { timeout: 120000 });
    await page.evaluate(() => document.fonts.ready);
    if (output) {
      const paginate = await fs.readFile(path.join(__dirname, 'paginate.js'), 'utf8');
      await page.evaluate(paginate + '\npaginate()');
      await page.evaluate(async () => {
        await Promise.all([...document.images].map(img => img.decode()));
        await document.fonts.ready;
      });
    }
    const issues = await page.evaluate(() => {
      const issues = [];
      for (const img of document.images) {
        if (!img.naturalWidth) issues.push('画像の読み込み失敗 ' + img.alt);
      }
      for (const slide of document.querySelectorAll('.slide')) {
        const { left, right, top, height } = slide.getBoundingClientRect();
        const scale = height / 720;
        const content = slide.querySelector('.content');
        const limit = top + scale * (slide.matches('.cover,.chapter') ? 696 : 688);
        for (const el of slide.querySelectorAll('h2, .content *')) {
          const r = el.getBoundingClientRect();
          if (r.right > right + 0.5 || r.left < left - 0.5 || r.bottom > limit + .5 ||
              el.scrollWidth > el.clientWidth + 1 && el.clientWidth) {
            issues.push([slide.id, el.tagName, Math.round((r.bottom - top) / scale), el.textContent.slice(0, 48)]);
            break;
          }
        }
        if (content.scrollHeight > content.clientHeight + 1) {
          issues.push([slide.id, '本文の超過', content.scrollHeight - content.clientHeight]);
        }
      }
      for (const paper of document.querySelectorAll('.paper')) {
        const main = paper.querySelector('main');
        if (main.scrollHeight > main.clientHeight + 2 && !paper.matches('.divider, .title')) {
          issues.push([paper.id, '縦の超過', main.scrollHeight - main.clientHeight]);
        }
        for (const el of main.querySelectorAll('td,th,pre,.body-block,.index-line,.slide .content')) {
          if (el.scrollWidth > el.clientWidth + 2) issues.push([paper.id, '横の超過', el.textContent.slice(0, 35)]);
        }
        if (main.lastElementChild?.hasAttribute('data-keep')) issues.push([paper.id, '見出しが単独']);
      }
      return issues;
    });
    if (issues.length) throw new Error(JSON.stringify(issues, null, 1));
    const report = await page.evaluate(() => {
      const papers = [...document.querySelectorAll('.paper')];
      const slides = [...document.querySelectorAll('.deck > .slide')];
      const outline = papers.length ? [...document.querySelectorAll('.contents-line')].map(a =>
        [Number(a.className.at(-1)), a.firstElementChild.textContent, Number(a.lastElementChild.textContent)]
      ) : slides.map((s, i) => {
        const name = s.querySelector('h2,h3')?.textContent || (s.matches('.credits') ? '奥付' : '終了');
        return [s.matches('.cover,.trademarks,.chapter,.credits,.closing,#slide-intro,#slide-p286-f08') ? 1 : 2, name, i + 1];
      });
      const links = [];
      const pages = papers.length ? papers : slides;
      pages.forEach((p, i) => {
        for (const a of p.querySelectorAll('a[href]')) {
          const to = a.hash.startsWith('#page-') ? Number(a.hash.slice(6)) : a.href;
          if (typeof to === 'number' && Number(a.lastElementChild?.textContent || a.textContent) !== to) {
            throw new Error('リンクと表示ページの不一致 ' + a.textContent);
          }
          links.push([i + 1, to]);
        }
      });
      const title = pages[0].querySelector('.title-line, .cover > h2');
      const titleSize = title ? parseFloat(getComputedStyle(title).fontSize) * .75 : null;
      return { count: pages.length, outline, links, titleSize };
    });
    if (output) await fs.writeFile(output, await page.content());
    await page.pdf({path: target, preferCSSPageSize: true, printBackground: true, timeout: 180000});
    console.log(JSON.stringify(report));
    await page.close();
  } finally {
    await browser.close();
  }
}

print(...process.argv.slice(2)).catch(error => {
  console.error(error);
  process.exitCode = 1;
});
