// Flashcards built from the quiz banks on the page: question on the front, answer + explanation on the back.
{
  const box = document.querySelector('.flash');
  if (box) {
    const cards = [];
    document.querySelectorAll('.quiz').forEach(q => {
      let bank = [];
      try { bank = JSON.parse(q.querySelector('script[type="application/json"]').textContent); } catch (e) {}
      bank.forEach(b => cards.push({ u: q.dataset.unit, q: b[0], a: b[1][0], e: b[2] }));
    });
    const sel = box.querySelector('.funit');
    const card = box.querySelector('.fcard');
    const front = box.querySelector('.ffront p');
    const tag = box.querySelector('.ftag');
    const ans = box.querySelector('.fa');
    const exp = box.querySelector('.fe');
    const fq = box.querySelector('.fq');
    const R = ['', 'I', 'II', 'III', 'IV', 'V'];
    const count = box.querySelector('.fcount');
    let deck = [], i = 0;
    const show = () => {
      card.classList.remove('flipped');
      if (!deck.length) { front.textContent = 'No cards.'; count.textContent = ''; return; }
      const c = deck[i];
      tag.textContent = 'Unit ' + (R[c.u] || c.u);
      if (fq) fq.textContent = c.q;
      front.textContent = c.q;
      ans.textContent = c.a;
      exp.textContent = c.e;
      count.textContent = `Card ${i + 1} of ${deck.length}`;
    };
    const build = (shuffle) => {
      deck = cards.filter(c => sel.value === 'all' || c.u === sel.value);
      if (shuffle) for (let k = deck.length - 1; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [deck[k], deck[j]] = [deck[j], deck[k]]; }
      i = 0; show();
    };
    const flip = () => card.classList.toggle('flipped');
    card.addEventListener('click', flip);
    card.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); flip(); } if (e.key === 'ArrowRight') next(); if (e.key === 'ArrowLeft') prev(); });
    const next = () => { if (deck.length) { i = (i + 1) % deck.length; show(); } };
    const prev = () => { if (deck.length) { i = (i - 1 + deck.length) % deck.length; show(); } };
    box.querySelector('.fnext').addEventListener('click', next);
    box.querySelector('.fprev').addEventListener('click', prev);
    box.querySelector('.fflip').addEventListener('click', flip);
    box.querySelector('.fshuf').addEventListener('click', () => build(true));
    sel.addEventListener('change', () => build(false));
    build(true);
  }
}
