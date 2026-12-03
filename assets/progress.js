// Progress tracking saved in this browser (localStorage). Works without an account; clears if browser data is cleared.
window.PSL = (() => {
  const P = 'psl:';
  const get = (k, d) => { try { const v = localStorage.getItem(P + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
  const set = (k, v) => { try { localStorage.setItem(P + k, JSON.stringify(v)); } catch (e) {} };
  return {
    get, set,
    studied: key => !!get(key + ':studied', false),
    setStudied: (key, v) => set(key + ':studied', !!v),
    best: key => get(key + ':best', null),
    saveScore: (key, pct) => { const b = get(key + ':best', null); if (b == null || pct > b) set(key + ':best', pct); },
    wrong: key => get(key + ':wrong', []),
    addWrong: (key, q) => { const w = get(key + ':wrong', []); if (!w.includes(q)) { w.push(q); set(key + ':wrong', w); } },
    removeWrong: (key, q) => set(key + ':wrong', get(key + ':wrong', []).filter(x => x !== q)),
  };
})();

// "Mark unit as studied" buttons and ticks in the unit bar
{
  const paint = () => {
    for (const b of document.querySelectorAll('.studied')) {
      const on = PSL.studied(b.dataset.key);
      b.classList.toggle('done', on);
      b.setAttribute('aria-pressed', on);
      b.textContent = on ? '✓ Unit studied — tap to undo' : 'Mark this unit as studied';
    }
    for (const a of document.querySelectorAll('.units a[data-key]')) {
      a.classList.toggle('done', PSL.studied(a.dataset.key));
    }
  };
  for (const b of document.querySelectorAll('.studied')) {
    b.addEventListener('click', () => { PSL.setStudied(b.dataset.key, !PSL.studied(b.dataset.key)); paint(); });
  }
  paint();
}

// Progress summary on the Semester 1 hub
{
  for (const card of document.querySelectorAll('[data-progress]')) {
    const slug = card.dataset.progress;
    let studied = 0, scores = [], mistakes = 0;
    for (let u = 1; u <= 5; u++) {
      const key = slug + ':u' + u;
      if (PSL.studied(key)) studied++;
      const b = PSL.best(key); if (b != null) scores.push(b);
      mistakes += PSL.wrong(key).length;
    }
    const avg = scores.length ? Math.round(scores.reduce((a, b) => a + b, 0) / scores.length) : null;
    const bar = card.querySelector('.pbar i');
    if (bar) bar.style.width = (studied / 5 * 100) + '%';
    const t = card.querySelector('.ptext');
    if (t) t.textContent = `${studied}/5 units studied` + (avg != null ? ` · quiz best avg ${avg}%` : '') + (mistakes ? ` · ${mistakes} mistakes to review` : '');
  }
}
