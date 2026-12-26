(() => {
  'use strict';
  const board = document.getElementById('macro-article-board');
  const cards = document.getElementById('mab-col1');
  if (!board || !cards) return;
  const issue = board.querySelector('.mab-head > span');
  const base = new URL('./', document.baseURI);
  const manifest = new URL('assets/data/publication-manifest.json', base);
  const dateParts = Object.fromEntries(new Intl.DateTimeFormat('en-CA', {
    timeZone: 'Asia/Seoul', year: 'numeric', month: '2-digit', day: '2-digit'
  }).formatToParts(new Date()).map(({ type, value }) => [type, value]));
  const day = `${dateParts.year}-${dateParts.month}-${dateParts.day}`;
  const allowedEdition = new Set(['daily', 'briefing', 'extra', 'after_cutoff_extra', 'special', 'local']);
  function articleKey(value) {
    try {
      const url = new URL(value, base);
      if (url.origin !== base.origin || !url.pathname.startsWith(base.pathname) || url.search || url.hash) return '';
      const relative = url.pathname.slice(base.pathname.length);
      return /^(?:\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.html|briefing\/\d{4}-\d{2}-\d{2}(?:-[a-z0-9-]+)?\.html)$/.test(relative) ? relative : '';
    } catch { return ''; }
  }
  // Reuse the current front-page editorial wording only for links confirmed in the manifest.
  const front = new Map();
  for (const a of cards.querySelectorAll('a.mab-item')) {
    const key = articleKey(a.getAttribute('href'));
    if (!key || front.has(key)) continue;
    front.set(key, {
      title: [...a.childNodes].filter(n => n.nodeType === Node.TEXT_NODE).map(n => n.textContent).join('').trim(),
      summary: a.querySelector('em')?.textContent.trim() || ''
    });
  }
  // Static front-page items are the fallback: if the publication ledger has
  // no row for today yet (or cannot be loaded), keep showing the latest
  // static articles instead of blanking the board.
  const staticItems = [...cards.querySelectorAll('a.mab-item')];
  function keepStatic(message) {
    if (!staticItems.length) { update([], message); return; }
    const dates = staticItems.map(a => (a.getAttribute('href') || '').match(/\d{4}-\d{2}-\d{2}/)?.[0] || '');
    const latest = dates.reduce((max, d) => (d > max ? d : max), '');
    const keep = latest ? staticItems.filter((a, i) => dates[i] === latest) : staticItems;
    cards.replaceChildren(...keep);
    if (message) board.dataset.editionNotice = message;
    else delete board.dataset.editionNotice;
    if (issue) issue.textContent = `${(latest || day).replaceAll('-', '.')} · ${keep.length}편 · 한국어`;
    board.dispatchEvent(new Event('dailyshot-board-ready'));
  }
  function update(nodes, message = '') {
    cards.replaceChildren(...nodes);
    if (message) board.dataset.editionNotice = message;
    else delete board.dataset.editionNotice;
    if (issue) issue.textContent = `${day.replaceAll('-', '.')} · ${nodes.length}편 · 한국어`;
    board.dispatchEvent(new Event('dailyshot-board-ready'));
  }
  async function copy(key, row) {
    if (front.get(key)?.title) return front.get(key);
    try {
      const res = await fetch(new URL(key, base), { credentials: 'omit', mode: 'same-origin', redirect: 'error' });
      if (!res.ok) throw new Error('article');
      const doc = new DOMParser().parseFromString(await res.text(), 'text/html');
      return {
        title: doc.querySelector('h1')?.textContent.trim() || row.section,
        summary: doc.querySelector('meta[name="description"]')?.content.trim() || ''
      };
    } catch { return { title: row.section, summary: '' }; }
  }
  async function render() {
    const res = await fetch(manifest, { cache: 'no-cache', credentials: 'omit', mode: 'same-origin', redirect: 'error' });
    if (!res.ok) throw new Error('manifest');
    const data = await res.json();
    if (!Array.isArray(data.items)) throw new Error('items');
    const seen = new Set();
    const rows = [];
    for (const row of data.items) {
      if (row?.date !== day || row.status !== 'published_verified' || row.channel !== 'web' || row.language !== 'ko' ||
          !allowedEdition.has(row.edition) || typeof row.section !== 'string' || !row.section.trim() || typeof row.url !== 'string') continue;
      const key = articleKey(row.url);
      if (!key || seen.has(key)) continue;
      seen.add(key);
      rows.push({ key, row });
    }
    const nodes = await Promise.all(rows.map(async ({ key, row }) => {
      const { title, summary } = await copy(key, row);
      const a = document.createElement('a');
      a.className = 'mab-item';
      a.href = new URL(key, base).href;
      const desk = document.createElement('small');
      desk.textContent = row.section;
      const blurb = document.createElement('em');
      blurb.textContent = summary;
      a.append(desk, document.createTextNode(title), blurb);
      return a;
    }));
    if (!nodes.length) { keepStatic('공개 장부에 오늘 행이 없어 최신 기사를 표시합니다.'); return; }
    update(nodes, '');
    board.dispatchEvent(new CustomEvent('dailyshot-verified-issue', { detail: {
      day,
      articles: rows.flatMap(({ key, row }, i) => row.edition === 'briefing' ? [] : [{
        id: row.id, href: key, section: row.section,
        title: nodes[i].childNodes[1].textContent, summary: nodes[i].querySelector('em').textContent
      }])
    } }));
  }
  // Do not clear the static board while the ledger loads.
  render().catch(() => keepStatic('공개 장부를 불러오지 못해 최신 기사를 표시합니다.'));
})();
