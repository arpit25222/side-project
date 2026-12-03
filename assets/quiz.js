// Multiple-choice quizzes: tap an option to see if it is right, with an explanation and a running score.
{
  for (const quiz of document.querySelectorAll('.quiz')) {
    const qs = [...quiz.querySelectorAll('.qn')];
    const score = quiz.querySelector('.qs');
    const update = () => {
      const done = qs.filter(q => q.dataset.done).length;
      const right = qs.filter(q => q.dataset.done === 'right').length;
      score.textContent = done === qs.length
        ? `Score: ${right} / ${qs.length}` + (right === qs.length ? ' — perfect!' : right >= qs.length * 0.6 ? ' — good, review the ones you missed.' : ' — read the unit again and retry.')
        : `Answered ${done} of ${qs.length} · ${right} correct`;
    };
    for (const q of qs) {
      const btns = [...q.querySelectorAll('.opts button')];
      const exp = q.querySelector('.qe');
      btns.forEach(b => b.addEventListener('click', () => {
        if (q.dataset.done) return;
        const ok = b.dataset.c === '1';
        q.dataset.done = ok ? 'right' : 'wrong';
        b.classList.add(ok ? 'ok' : 'no');
        btns.forEach(x => { x.disabled = true; if (x.dataset.c === '1') x.classList.add('ok'); });
        exp.hidden = false;
        exp.firstChild.textContent = ok ? 'Correct. ' : 'Not quite. ';
        update();
      }));
    }
    quiz.querySelector('.qreset').addEventListener('click', () => {
      for (const q of qs) {
        delete q.dataset.done;
        q.querySelector('.qe').hidden = true;
        q.querySelectorAll('.opts button').forEach(x => { x.disabled = false; x.classList.remove('ok', 'no'); });
      }
      update();
    });
    update();
  }
}
