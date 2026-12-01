/* Personal marks preserve the source text and are stored per page in this browser. */
(() => {
  const root = document.querySelector('main');
  if (!root) return;
  const styles = [
    ['bold','B','核心加粗'], ['ink','Aa','蓝色关键词'], ['wash','▰','暖金底纹'],
    ['line','━','青绿实线'], ['dash','┄','玫红虚线'], ['bar','▏','证据侧线']
  ];
  const eligible = 'p,li,dd,blockquote,td';
  const storage = 'wb-marks-v1:' + new URL(location.href).pathname.replace(/\/$/, '/index.html');
  let notes = [];
  try { notes = JSON.parse(localStorage.getItem(storage) || '[]'); } catch {}
  if (!Array.isArray(notes)) notes = [];
  const save = () => { try { localStorage.setItem(storage, JSON.stringify(notes)); } catch {} };
  const panel = document.createElement('section');
  panel.className = 'personal-drawer';
  panel.hidden = true;
  panel.id = 'personal-drawer';
  panel.setAttribute('aria-labelledby', 'personal-title');
  panel.innerHTML = `
    <header><strong id="personal-title">本页笔记</strong><button type="button" data-close-mark aria-label="关闭本页笔记">×</button></header>
    <p class="personal-guide">在正文选中文字，再点下方样式。点击笔记可回到原段。</p>
    <div class="personal-tools" role="group" aria-label="选中文字的标记样式"></div>
    <p class="personal-status" role="status"></p>
    <ol class="personal-list"></ol>`;
  document.body.append(panel);
  const tools = panel.querySelector('.personal-tools');
  const status = panel.querySelector('.personal-status');
  const list = panel.querySelector('ol');
  const ribbon = document.createElement('div');
  ribbon.className = 'personal-ribbon';
  ribbon.setAttribute('role', 'group');
  ribbon.setAttribute('aria-label', '标记选中文字');
  ribbon.hidden = true;
  document.body.append(ribbon);
  for (const [kind,icon,label] of styles) {
    const button = document.createElement('button');
    button.type = 'button';
    button.dataset.mark = kind;
    button.className = 'pm-sample pm-' + kind;
    button.textContent = icon;
    button.title = label;
    button.setAttribute('aria-label', label);
    tools.append(button);
    ribbon.append(button.cloneNode(true));
  }
  let selection, opener, captureTimer, pendingScan;
  const found = new Map();
  const marked = new WeakMap();

  function blockAt(node) {
    const el = node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement;
    if (el?.closest('h1,h2,h3,h4,summary,button,nav,svg,.hero,footer,#srcnote')) return null;
    return el?.closest(eligible);
  }

  function hash(text) {
    let n = 2166136261;
    for (let i = 0; i < text.length; i++) n = Math.imul(n ^ text.charCodeAt(i), 16777619);
    return (n >>> 0).toString(36);
  }

  function keyFor(block) {
    if (block.dataset.seg) return 'seg:' + block.dataset.seg;
    const owner = block.closest('[id]:not(#main)') || block.closest('.blk')?.querySelector('h2[id]');
    return (owner?.id || 'page') + '/' + hash(block.textContent.trim());
  }

  function rememberSelection() {
    const current = getSelection();
    if (!current || current.isCollapsed || !current.rangeCount) {
      ribbon.hidden = true;
      return;
    }
    const range = current.getRangeAt(0);
    const block = blockAt(range.startContainer);
    if (!block || blockAt(range.endContainer) !== block || !root.contains(block)) {
      selection = null;
      ribbon.hidden = true;
      return;
    }
    const quote = range.toString();
    if (!quote.trim() || quote.length > 900) { selection = null; ribbon.hidden = true; return; }
    const prefix = document.createRange();
    prefix.selectNodeContents(block);
    prefix.setEnd(range.startContainer, range.startOffset);
    selection = {block,key:keyFor(block),start:prefix.toString().length,quote};
    ribbon.hidden = !panel.hidden;
  }

  function inlineMark(block, note) {
    if (block.textContent.slice(note.start, note.start + note.quote.length) !== note.quote) return;
    const ranges = [];
    const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT);
    let offset = 0;
    while (walker.nextNode()) {
      const node = walker.currentNode;
      const from = Math.max(0,note.start-offset);
      const to = Math.min(node.length,note.start+note.quote.length-offset);
      if (from < to) ranges.push([node,from,to]);
      offset += node.length;
    }
    for (const [node, from, to] of ranges) {
      const range = document.createRange();
      range.setStart(node, from);
      range.setEnd(node, to);
      const mark = document.createElement('span');
      mark.className = 'personal-mark pm-' + note.kind;
      mark.dataset.markId = note.id;
      range.surroundContents(mark);
    }
  }

  function paint(block) {
    if (!block.isConnected) return;
    const key = keyFor(block);
    const matches = notes.filter(note => note.key === key);
    const signature = matches.map(note => note.id + note.kind).join(',');
    if (marked.get(block) === signature || (!signature && !marked.has(block))) return;
    if (matches.length) found.set(key, block);
    marked.set(block, signature);
    for (const mark of block.querySelectorAll('.personal-mark')) mark.replaceWith(...mark.childNodes);
    block.normalize();
    for (const note of matches) inlineMark(block, note);
  }

  function scan(subtree = root) {
    if (subtree.matches?.(eligible)) paint(subtree);
    for (const node of subtree.querySelectorAll?.(eligible) || []) paint(node);
  }

  function locate(note) {
    let block = found.get(note.key);
    if (!block?.isConnected) {
      scan();
      block = found.get(note.key);
    }
    if (!block?.isConnected) {
      const id = note.key.split('/')[0];
      const card = document.getElementById(id);
      if (card?.matches('.bk[id^="bk-"]')) {
        window.__goTo?.('b-' + id.slice(3));
        scan();
        block = found.get(note.key);
      }
    }
    if (!block?.isConnected) { status.textContent = '该标记的原段暂未展开。'; return; }
    for (let item = block.closest('details'); item; item = item.parentElement.closest('details')) item.open = true;
    block.scrollIntoView({block:'center',behavior:'instant'});
    status.textContent = '已定位原段。';
  }

  function draw() {
    list.replaceChildren();
    for (const note of notes) {
      const row = document.createElement('li');
      const read = document.createElement('button');
      const remove = document.createElement('button');
      read.type = remove.type = 'button';
      read.className = 'pm-' + note.kind;
      read.textContent = note.quote;
      read.addEventListener('click', () => locate(note));
      remove.textContent = '删除';
      remove.setAttribute('aria-label', '删除此条标记');
      remove.addEventListener('click', () => {
        notes = notes.filter(item => item.id !== note.id);
        save();
        const block = found.get(note.key);
        if (block) paint(block);
        draw();
        status.textContent = '已删除标记。';
      });
      row.append(read,remove);
      list.append(row);
    }
  }

  function apply(button) {
    if (!selection?.block.isConnected) { status.textContent = '请先在同一段中选中文字。'; return; }
    const {block,key,start,quote} = selection;
    if (block.textContent.slice(start,start+quote.length) !== quote) return;
    notes = notes.filter(note => note.key !== key || note.start + note.quote.length <= start || note.start >= start + quote.length);
    notes.push({key,start,quote,kind:button.dataset.mark,id:Date.now().toString(36)+Math.random().toString(36).slice(2,6)});
    save();
    paint(block);
    draw();
    getSelection()?.removeAllRanges();
    selection = null;
    ribbon.hidden = true;
    status.textContent = '已保存标记。';
  }

  function close() {
    panel.hidden = true;
    opener?.setAttribute('aria-expanded','false');
    opener?.focus({preventScroll:true});
  }

  document.addEventListener('selectionchange', () => {
    clearTimeout(captureTimer);
    captureTimer = setTimeout(rememberSelection,120);
  });
  for (const controls of [tools,ribbon]) {
    controls.addEventListener('pointerdown',event => { if (event.target.closest('[data-mark]')) event.preventDefault(); });
    controls.addEventListener('click',event => {
      const button = event.target.closest('[data-mark]');
      if (button) apply(button);
    });
  }
  panel.querySelector('[data-close-mark]').addEventListener('click',close);
  document.querySelectorAll('[data-a="notes"]').forEach(button => {
    button.setAttribute('aria-controls',panel.id);
    button.setAttribute('aria-expanded','false');
    button.addEventListener('click', () => {
      if (!panel.hidden) return close();
      opener = button;
      opener.setAttribute('aria-expanded','true');
      panel.hidden = false;
      ribbon.hidden = true;
      draw();
      panel.querySelector('[data-close-mark]').focus({preventScroll:true});
    });
  });
  document.addEventListener('keydown',event => { if (event.key === 'Escape' && !panel.hidden) close(); });

  function queue() {
    if (pendingScan || !notes.length) return;
    const idle = window.requestIdleCallback || (callback => setTimeout(callback, 80));
    pendingScan = idle(() => { pendingScan = 0; scan(); }, {timeout:260});
  }
  new MutationObserver(records => {
    if (records.some(record => [...record.addedNodes].some(node => node.nodeType === 1
      && !node.matches('.personal-mark') && (node.matches(eligible) || node.querySelector(eligible))))) queue();
  }).observe(root,{childList:true,subtree:true});
  queue();
})();
