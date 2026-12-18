// Edgeで実際のフォントと図の寸法を確定してから、同じDOMをHTMLとPDFに使う。
function paginate() {
  // 元の改ページで分かれていた社員テーブルを一つに戻す。
  const continuation = document.querySelector('[data-part="ex06"] [data-ids="p050-table01"]');
  if (continuation) {
    const first = continuation.previousElementSibling;
    first.querySelector('tbody').append(...continuation.querySelectorAll('tbody tr'));
    first.dataset.ids += ' ' + continuation.dataset.ids;
    continuation.remove();
  }
  // ヒントの前で改ページするときは、対応する手順も一緒に送る。
  for (const task of document.querySelectorAll('.manuscript.exercise > :has(+ aside)')) {
    task.dataset.keep = '';
  }
  const source = [...document.body.children];
  const original = [...document.querySelectorAll(
    '.manuscript :is([data-ids], .body-block, h2, h3, figure, .slide-frame, .code-row, .explanation-item, tbody tr, img)')];
  const toc = [];
  for (const part of source) {
    if (part.classList.contains('divider')) {
      toc.push([1, part.querySelector('h1').textContent, part]);
    } else if (part.classList.contains('index-source')) {
      toc.push([1, '索引', part]);
    } else {
      for (const h of part.querySelectorAll('[data-depth]')) {
        toc.push([Number(h.dataset.depth), h.textContent, h]);
      }
    }
  }
  document.body.replaceChildren();
  const pages = [];
  const anchors = new Map();
  let currentPart = '';
  let column;

  function append(paper) {
    pages.push(paper);
    paper.id = 'page-' + pages.length;
    paper.dataset.part = currentPart;
    document.body.append(paper);
    return paper;
  }
  function create(kind, header = '', numbered = true) {
    const paper = document.createElement('section');
    paper.className = 'paper ' + kind;
    if (header) {
      const h = document.createElement('header');
      h.textContent = header;
      paper.append(h);
    }
    paper.append(document.createElement('main'));
    if (numbered) {
      const footer = document.createElement('footer');
      footer.textContent = pages.length + 1;
      paper.append(footer);
    }
    return append(paper).querySelector('main');
  }
  function odd() {
    if (pages.length % 2) create('blank', '', false);
  }
  function fits(el) {
    return el.getBoundingClientRect().bottom <= column.getBoundingClientRect().bottom + .1;
  }
  function nextColumn(open) {
    const headings = [];
    while (column.lastElementChild?.hasAttribute('data-keep')) {
      const h = column.lastElementChild;
      headings.unshift(h);
      h.remove();
    }
    if (column.childElementCount) column = open();
    column.append(...headings);
  }
  function splitCard(card, open) {
    // ヘッダーと列幅を再掲し、コード行・表の行・解説項目は途中で切らない。
    const selector = card.matches('.table-card') ? 'tbody' : '.card-content';
    const container = card.querySelector(selector);
    const rows = [...container.children];
    const footer = card.querySelector('.card-footer');
    footer?.remove();
    container.replaceChildren();
    let part = card;
    let area = container;
    column.append(part);
    for (const row of rows) {
      area.append(row);
      if (row === rows.at(-1) && footer) part.append(footer);
      if (fits(part)) continue;
      footer?.remove();
      row.remove();
      if (area.childElementCount) {
        part = card.cloneNode(true);
        area = part.querySelector(selector);
        area.replaceChildren();
        const label = part.querySelector('.continuation');
        if (label) label.textContent = '（続き）';
        part.removeAttribute('data-ids');
      } else {
        part.remove();
      }
      nextColumn(open);
      column.append(part);
      area.append(row);
      if (row === rows.at(-1) && footer) part.append(footer);
      if (!fits(part)) throw new Error('行が1ページに収まりません ' + card.dataset.ids);
    }
  }
  function flow(items, open) {
    column = open();
    for (const el of items) {
      const previous = column.lastElementChild;
      const half = el.hasAttribute('data-half') && previous &&
        previous.getBoundingClientRect().bottom > column.getBoundingClientRect().top + column.clientHeight / 2;
      if (previous && (el.hasAttribute('data-break') || half)) nextColumn(open);
      column.append(el);
      if (fits(el)) continue;
      const height = el.getBoundingClientRect().height;
      el.remove();
      // 単独で1ページに入る解説・表・コードは先頭から次ページに載せる。
      if (el.matches('.card') && !el.hasAttribute('data-keep') && height > column.clientHeight) {
        splitCard(el, open);
        continue;
      }
      nextColumn(open);
      column.append(el);
      if (!fits(el)) {
        if (!el.matches('.card')) throw new Error('本文が1ページに収まりません ' + el.outerHTML.slice(0, 160));
        el.remove();
        splitCard(el, open);
      }
    }
  }
  function balance(part) {
    // 節の終わりが数行だけ次頁へ送られた場合、直前の図や説明をまとめて移す。
    const columns = document.querySelectorAll('.body-page[data-part="' + part + '"] main');
    for (let i = 1; i < columns.length; i++) {
      const here = columns[i];
      const prev = columns[i - 1];
      if (here.firstElementChild.hasAttribute('data-break')) continue;
      const used = here.lastElementChild.getBoundingClientRect().bottom - here.getBoundingClientRect().top;
      if (used > here.clientHeight * .27) continue;
      const limit = prev.getBoundingClientRect().top + prev.clientHeight * .39;
      const tail = [];
      for (const item of [...prev.children].reverse()) {
        if (item.matches('.slide-frame, [data-break]') || item.getBoundingClientRect().top < limit) break;
        tail.unshift(item);
        if (item.previousElementSibling?.hasAttribute('data-keep')) continue;
        const height = prev.lastElementChild.getBoundingClientRect().bottom - item.getBoundingClientRect().top;
        if (height + used > here.clientHeight * .34) {
          here.prepend(...tail);
          break;
        }
      }
    }
  }
  function title(main, text) {
    const h = document.createElement('h1');
    h.className = 'page-title';
    h.textContent = text;
    main.append(h);
  }
  function contents() {
    const lines = toc.map(([depth, text], i) => {
      const link = document.createElement('a');
      link.className = 'contents-line depth' + depth;
      if (depth < toc[i + 1]?.[0]) link.dataset.keep = '';
      const label = document.createElement('span');
      label.textContent = text;
      link.append(label);
      link.insertAdjacentHTML('beforeend', '<span class="leader"></span><span>000</span>');
      return link;
    });
    flow(lines, () => {
      const first = pages.length === 2;
      const main = create('contents', first ? '' : '目次');
      if (first) title(main, '目次');
      return main;
    });
  }
  function index(part) {
    // 分割された表やコードの実際の行を優先し、行を持たないIDだけ外枠で補う。
    for (const item of [...document.querySelectorAll('[data-source-ids]'), ...document.querySelectorAll('[data-ids]')]) {
      const paper = item.closest('.paper');
      const ids = item.dataset.sourceIds || item.dataset.ids;
      for (const id of ids.split(/[ ,]/)) {
        const key = paper.dataset.part + ':' + id;
        if (!anchors.has(key)) anchors.set(key, paper.id);
      }
    }
    for (const field of part.querySelectorAll('.targets')) {
      const targets = field.dataset.refs.split(' ').map(ref => {
        if (!anchors.has(ref)) throw new Error('索引の参照先がありません ' + ref);
        return Number(anchors.get(ref).slice(5));
      });
      field.innerHTML = [...new Set(targets)].sort((a, b) => a - b)
        .map(n => '<a href="#page-' + n + '">' + n + '</a>').join('、');
    }
    odd();
    currentPart = 'index';
    let second;
    flow([...part.children], () => {
      if (second) {
        const next = second;
        second = null;
        return next;
      }
      const main = create('index', part.id ? '索引' : '');
      if (!part.id) {
        part.id = main.parentElement.id;
        title(main, '索引');
      }
      const area = document.createElement('div');
      area.className = 'index-area';
      second = document.createElement('div');
      area.append(document.createElement('div'), second);
      main.append(area);
      return area.firstElementChild;
    });
  }

  for (const part of source) {
    if (part.matches('.contents-source')) {
      contents();
    } else if (part.matches('.divider')) {
      odd();
      currentPart = part.dataset.part;
      append(part);
      if (/^\d+$/.test(currentPart)) create('verso', part.querySelector('h1').textContent);
    } else if (part.matches('.manuscript')) {
      const kind = part.matches('.exercise') ? 'body-page exercise' : 'body-page';
      flow([...part.children], () => create(kind, part.dataset.header));
      balance(currentPart);
    } else if (part.matches('.index-source')) {
      index(part);
    } else {
      if (part.matches('.back') && pages.length % 2 === 0) create('blank', '', false);
      append(part);
    }
  }
  const lines = document.querySelectorAll('.contents-line');
  toc.forEach(([, , target], i) => {
    const id = target.closest('.paper')?.id || target.id;
    lines[i].setAttribute('href', '#' + id);
    lines[i].lastElementChild.textContent = id.slice(5);
  });
  for (const item of original) {
    if (!item.isConnected) throw new Error('改ページで項目が欠落しました ' + item.outerHTML.slice(0, 120));
  }
  return pages.length;
}
