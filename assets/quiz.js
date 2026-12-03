// Random multiple-choice quizzes with progress and mistake practice.
// Each .quiz holds its full question bank as JSON. A normal set shows 5 random questions
// (shuffled options), avoiding repeats until the bank is used up. Wrong answers are remembered
// (via PSL in progress.js) and can be practised again with "Practise my mistakes".
{
  const PER_ROUND = 5;
  const S = window.PSL || { saveScore() {}, addWrong() {}, removeWrong() {}, wrong: () => [], best: () => null };
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };

  for (const quiz of document.querySelectorAll('.quiz')) {
    let bank = [];
    try { bank = JSON.parse(quiz.querySelector('script[type="application/json"]').textContent); } catch (e) { continue; }
    const key = quiz.dataset.key || '';
    const list = quiz.querySelector('.qlist');
    const score = quiz.querySelector('.qs');
    const roundLbl = quiz.querySelector('.qround');
    const nextBtn = quiz.querySelector('.qnext');
    const mistBtn = quiz.querySelector('.qmist');
    let unseen = [], round = 0, current = [], mode = 'normal';

    const wrongIdx = () => { const w = S.wrong(key); return bank.map((b, i) => w.includes(b[0]) ? i : -1).filter(i => i >= 0); };
    const paintMist = () => {
      const n = wrongIdx().length;
      mistBtn.hidden = n === 0;
      mistBtn.textContent = `Practise my mistakes (${n})`;
    };
    const header = () => {
      const b = S.best(key);
      roundLbl.textContent = (mode === 'mistakes' ? 'Mistakes practice' : `Set ${round}`) + ` · ${bank.length}-question bank` + (b != null ? ` · your best: ${b}%` : '');
    };

    const update = () => {
      const done = current.filter(q => q.done).length;
      const right = current.filter(q => q.done === 'right').length;
      const n = current.length;
      if (done === n) {
        const pct = Math.round(right / n * 100);
        if (mode === 'normal') S.saveScore(key, pct);
        score.textContent = `Score: ${right} / ${n}` + (right === n ? ' — perfect!' : right >= n * 0.6 ? ' — good, review the ones you missed.' : ' — read the unit again and retry.');
        nextBtn.hidden = false;
        header();
      } else {
        score.textContent = `Answered ${done} of ${n} · ${right} correct`;
        nextBtn.hidden = true;
      }
      paintMist();
    };

    const render = pick => {
      list.textContent = '';
      current = pick.map((i, n) => {
        const [q, opts, exp] = bank[i];
        const state = { i, done: null };
        const box = el('div', 'qn');
        box.appendChild(el('p', 'qq', `${n + 1}. ${q}`));
        const optsBox = el('div', 'opts');
        const expBox = el('p', 'qe');
        expBox.hidden = true;
        const verdict = el('b', null, '');
        expBox.appendChild(verdict);
        expBox.appendChild(document.createTextNode(exp));
        const btns = shuffle(opts.map((t, k) => ({ t, ok: k === 0 }))).map(o => {
          const b = el('button', null, o.t);
          b.type = 'button';
          b.addEventListener('click', () => {
            if (state.done) return;
            state.done = o.ok ? 'right' : 'wrong';
            if (o.ok) S.removeWrong(key, q); else S.addWrong(key, q);
            b.classList.add(o.ok ? 'ok' : 'no');
            btns.forEach(x => { x.b.disabled = true; if (x.ok) x.b.classList.add('ok'); });
            verdict.textContent = o.ok ? 'Correct. ' : 'Not quite. ';
            expBox.hidden = false;
            update();
          });
          optsBox.appendChild(b);
          return { b, ok: o.ok };
        });
        box.appendChild(optsBox);
        box.appendChild(expBox);
        list.appendChild(box);
        return state;
      });
      header();
      update();
    };

    const newRound = () => {
      mode = 'normal';
      if (unseen.length < PER_ROUND) {
        const last = new Set(current.map(q => q.i));
        const rest = shuffle(bank.map((_, i) => i).filter(i => !last.has(i) && !unseen.includes(i)));
        unseen = unseen.concat(rest);
      }
      round++;
      render(unseen.splice(0, PER_ROUND));
    };
    const mistakesRound = () => {
      const w = shuffle(wrongIdx()).slice(0, PER_ROUND);
      if (!w.length) return;
      mode = 'mistakes';
      render(w);
    };

    unseen = shuffle(bank.map((_, i) => i));
    nextBtn.addEventListener('click', () => { newRound(); quiz.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    mistBtn.addEventListener('click', () => { mistakesRound(); quiz.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    newRound();
  }
}
