// Step player for every .anim plate on a page.
// Each plate: an <svg>, a <details> with <ol class="steps">, and controls.
// Step k adds classes s1..sk to the svg, so CSS rules like `.s3 #x{...}` apply from step 3 on.
{
  for (const a of document.querySelectorAll('.anim')) {
    const svg = a.querySelector('svg');
    const items = [...a.querySelectorAll('.steps li')];
    const n = items.length;
    const cap = a.querySelector('.cap');
    const cnt = a.querySelector('.cnt');
    const play = a.querySelector('.play');
    const prev = a.querySelector('.prev');
    const next = a.querySelector('.next');
    const dots = a.querySelector('.dots');
    const prog = a.querySelector('.prog i');
    dots.innerHTML = items.map((_, j) => `<button type="button" aria-label="Step ${j + 1}">${j + 1}</button>`).join('');
    const dotBtns = [...dots.children];
    let i = 0, timer = null;

    const go = k => {
      i = Math.max(0, Math.min(n - 1, k));
      for (let s = 1; s < 7; s++) svg.classList.toggle('s' + s, s <= i);
      svg.dataset.step = i;
      items.forEach((li, j) => li.style.fontWeight = j === i ? '700' : '');
      dotBtns.forEach((b, j) => b.classList.toggle('cur', j === i));
      if (prog) prog.style.width = ((i + 1) / n * 100) + '%';
      cap.textContent = items[i].textContent;
      cnt.textContent = `Step ${i + 1} of ${n}`;
      prev.disabled = i === 0;
      next.disabled = i === n - 1;
    };
    const stop = () => { clearInterval(timer); timer = null; play.textContent = 'Play'; };

    play.addEventListener('click', () => {
      if (timer) return stop();
      if (i === n - 1) go(0);
      play.textContent = 'Pause';
      timer = setInterval(() => { if (i >= n - 1) return stop(); go(i + 1); }, 4200);
    });
    prev.addEventListener('click', () => { stop(); go(i - 1); });
    next.addEventListener('click', () => { stop(); go(i + 1); });
    dotBtns.forEach((b, j) => b.addEventListener('click', () => { stop(); go(j); }));
    a.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { stop(); go(i + 1); }
      if (e.key === 'ArrowLeft') { stop(); go(i - 1); }
    });
    go(0);
  }
}
