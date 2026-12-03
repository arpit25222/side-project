// Random multiple-choice quizzes.
// Each .quiz holds its full question bank as JSON. Every round shows 5 random questions
// (with shuffled options), avoiding questions already seen until the whole bank has been used.
{
  const PER_ROUND = 5;
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };

  for (const quiz of document.querySelectorAll('.quiz')) {
    let bank = [];
    try { bank = JSON.parse(quiz.querySelector('script[type="application/json"]').textContent); } catch (e) { continue; }
    const list = quiz.querySelector('.qlist');
    const score = quiz.querySelector('.qs');
    const roundLbl = quiz.querySelector('.qround');
    const nextBtn = quiz.querySelector('.qnext');
    let unseen = [], round = 0, current = [];

    const update = () => {
      const done = current.filter(q => q.done).length;
      const right = current.filter(q => q.done === 'right').length;
      const n = current.length;
      if (done === n) {
        score.textContent = `Score: ${right} / ${n}` + (right === n ? ' — perfect!' : right >= n * 0.6 ? ' — good, review the ones you missed.' : ' — read the unit again and retry.');
        nextBtn.hidden = false;
      } else {
        score.textContent = `Answered ${done} of ${n} · ${right} correct`;
        nextBtn.hidden = true;
      }
    };

    const newRound = () => {
      if (unseen.length < PER_ROUND) {
        // refill with everything not in the round just shown, so the next set always looks new
        const last = new Set(current.map(q => q.i));
        const rest = shuffle(bank.map((_, i) => i).filter(i => !last.has(i) && !unseen.includes(i)));
        unseen = unseen.concat(rest);
      }
      const pick = unseen.splice(0, PER_ROUND);
      round++;
      roundLbl.textContent = `Set ${round} · ${bank.length} questions in this unit's bank`;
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
      update();
    };

    unseen = shuffle(bank.map((_, i) => i));
    nextBtn.addEventListener('click', () => { newRound(); quiz.scrollIntoView({ behavior: 'smooth', block: 'start' }); });
    newRound();
  }
}
