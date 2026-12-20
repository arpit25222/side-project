# Builds search-index.json (site root) and search/index.html from the generated pages.
import json, os, re
from bs4 import BeautifulSoup
from notes import HEAD, nav2, SITE

def clean(t):
    return re.sub(r'\s+', ' ', t).strip()

entries = []
def add(url, page, title, text, kind):
    entries.append({'u': url, 'p': page, 't': clean(title), 'x': clean(text)[:600], 'k': kind})

subjects = {'bp101t': 'BP101T Python', 'bp102t': 'BP102T General Pharmacy', 'bp103t': 'BP103T Psychology', 'bp104t': 'BP104T HAP + Pathophysiology', 'bp105t': 'BP105T Pharmacognosy', 'bp106t': 'BP106T Inorganic & Analytical'}

def plates(soup, base, page):
    for a in soup.select('section.anim'):
        add(base + '#' + a['id'], page, a.find('h2').get_text(), a.select_one('.sub').get_text() + ' ' + ' '.join(li.get_text() for li in a.select('.steps li')), 'Animation')

for slug, page in subjects.items():
    soup = BeautifulSoup(open(os.path.join(SITE, 'sem1', slug, 'index.html')).read(), 'html.parser')
    base = 'sem1/%s/index.html' % slug
    for unit in soup.select('section.unit'):
        h2 = unit.find('h2')
        for h3 in unit.select('.txt h3'):
            parts = []
            for sib in h3.find_next_siblings():
                if sib.name == 'h3': break
                parts.append(sib.get_text(' '))
            add(base + '#' + h3.get('id', unit['id']), page, h3.get_text(), ' '.join(parts), 'Notes · ' + h2.find('small').get_text().split(' ·')[0])
        for ex in unit.select('.exitem > p'):
            add(base + '#' + unit['id'], page, ex.get_text(), 'Exam-style practice question', 'Exam question')
    plates(soup, base, page)

for folder, page in (('pharmacology', 'Pharmacology animations'), ('pathophysiology', 'Pathophysiology animations'), ('inorganic-chemistry', 'Inorganic chemistry animations')):
    soup = BeautifulSoup(open(os.path.join(SITE, folder, 'index.html')).read(), 'html.parser')
    plates(soup, folder + '/index.html', page)

soup = BeautifulSoup(open(os.path.join(SITE, 'sem1', 'diagrams', 'index.html')).read(), 'html.parser')
for d in soup.select('section.dg'):
    add('sem1/diagrams/index.html#' + d['id'], 'Exam diagrams', d.find('h2').get_text(' '), ' '.join(t.get_text(' ') for t in d.select('text.dl')) + ' ' + d.select_one('.tipbox').get_text(' '), 'Diagram')
for tr in soup.select('table.mn tr')[1:]:
    td = [c.get_text() for c in tr.find_all('td')]
    add('sem1/diagrams/index.html#mnemonics', 'Mnemonics', td[0] + ': ' + td[1], td[2], 'Mnemonic')
soup = BeautifulSoup(open(os.path.join(SITE, 'ip-assays', 'index.html')).read(), 'html.parser')
for c in soup.select('.assay'):
    add('ip-assays/index.html#' + c['id'], 'IP Assays', c.find('h4').get_text(' '), c.get_text(' '), 'IP assay')
add('lab-analyzer/index.html', 'Lab report analyzer', 'Lab report analyzer', 'Paste a blood report: haemoglobin, glucose, HbA1c, lipids, creatinine, liver enzymes, TSH, electrolytes, vitamin D, B12, CRP, ESR flagged with ICD-10-CM codes and a scribe note', 'Tool')

json.dump(entries, open(os.path.join(SITE, 'search-index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(entries), 'search entries')

css = ''':root{--accent:#1f5fd6}
.sbox{display:flex;gap:8px;margin-top:16px;max-width:720px}
.sbox input{flex:1;height:52px;border-radius:12px;border:2px solid var(--accent);padding:0 16px;font-size:18px;background:var(--card);color:var(--ink)}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.chips button{height:36px;border-radius:999px;border:1px solid var(--line);background:var(--card);padding:0 14px;font-size:14px}
.res{display:grid;gap:12px;max-width:820px}
.res a{display:block;text-decoration:none;padding:14px 16px;border-radius:14px;background:var(--card);border:1px solid var(--line);box-shadow:0 4px 14px color-mix(in srgb,var(--accent) 8%,transparent)}
.res a:hover{border-color:var(--accent)}
.res .k{display:inline-block;font-size:12px;font-weight:700;color:#fff;background:var(--accent);border-radius:999px;padding:1px 9px;margin-right:6px}
.res .k.Animation{background:#d7263d}.res .k.Diagram,.res .k.Mnemonic{background:#e07a1f}.res .k.Exam{background:#8a4fae}
.res h3{font-size:18px;margin:6px 0 4px}
.res p{margin:0;color:var(--mute);font-size:15px}
.res mark{background:#ffe08a;color:inherit;border-radius:3px}
.count{color:var(--mute)}
'''
out = HEAD % ('Search the notes', 'Search all Pharma Study Lab notes, animations, diagrams and questions', '../', css)
out += nav2(1, 'Search')
out += ('<header class="head"><span class="ccode">Pharma Study Lab</span><h1>Search the notes</h1>'
        '<p>Find any topic across all six Semester 1 subjects, animations, exam questions, diagrams and mnemonics.</p>'
        '<form class="sbox" role="search" onsubmit="return false"><label class="sr" for="q">Search</label><input id="q" type="search" placeholder="Try: Soxhlet, SA node, EDTA, posology…" autocomplete="off"></form>'
        '<div class="chips">' + ''.join('<button type="button">%s</button>' % c for c in ['Soxhlet', 'limit test', 'ECG', 'buffer', 'alkaloids', 'posology', 'emulsion', 'Pandas', 'SPIKES']) + '</div></header>'
        '<main><p class="count" id="count" aria-live="polite">Loading…</p><div class="res" id="res"></div></main>'
        '<footer class="foot">Search runs in your browser.</footer>')
out += r'''<script>
{
  const q = document.getElementById('q'), res = document.getElementById('res'), count = document.getElementById('count');
  let data = [];
  const esc = s => s.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const hl = (s, terms) => { let h = esc(s); for (const t of terms) { if (t.length < 2) continue; h = h.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi'), '<mark>$1</mark>'); } return h; };
  const snippet = (x, terms) => { const n = norm(x); let i = -1; for (const t of terms) { i = n.indexOf(t); if (i >= 0) break; } const s = Math.max(0, i - 60); return (s ? '…' : '') + x.slice(s, s + 200) + (x.length > s + 200 ? '…' : ''); };
  const run = () => {
    const raw = q.value.trim();
    const terms = norm(raw).split(/\s+/).filter(Boolean);
    try { if (/^[a-z0-9 -]*$/i.test(raw)) history.replaceState(null, '', raw ? '#' + raw.replace(/ +/g, '-') : location.pathname); } catch (e) {}
    if (!terms.length) { res.textContent = ''; count.textContent = data.length + ' topics indexed. Type to search.'; return; }
    const scored = [];
    for (const e of data) {
      const t = norm(e.t), x = norm(e.x + ' ' + e.p);
      let score = 0, ok = true;
      for (const w of terms) { const a = t.includes(w), b = x.includes(w); if (!a && !b) { ok = false; break; } score += a ? 5 : 1; }
      if (ok) { if (t.startsWith(terms[0])) score += 3; scored.push([score, e]); }
    }
    scored.sort((a, b) => b[0] - a[0]);
    count.textContent = scored.length ? scored.length + ' result' + (scored.length > 1 ? 's' : '') : 'No results. Try a shorter or different word.';
    res.innerHTML = scored.slice(0, 40).map(([, e]) => '<a href="../' + esc(e.u) + '"><span class="k ' + esc(e.k.split(' ')[0]) + '">' + esc(e.k) + '</span><span class="count">' + esc(e.p) + '</span><h3>' + hl(e.t, terms) + '</h3><p>' + hl(snippet(e.x, terms), terms) + '</p></a>').join('');
  };
  q.addEventListener('input', run);
  document.querySelectorAll('.chips button').forEach(b => b.addEventListener('click', () => { q.value = b.textContent; run(); q.focus(); }));
  fetch('../search-index.json').then(r => r.json()).then(d => {
    data = d;
    const h = location.hash.slice(1).replace(/-/g, ' ');
    if (h) q.value = h;
    run();
  }).catch(() => { count.textContent = 'Search could not load. Open this site from its web address (not as a local file).'; });
}
</script></body></html>'''
os.makedirs(os.path.join(SITE, 'search'), exist_ok=True)
open(os.path.join(SITE, 'search', 'index.html'), 'w').write(out)
print('search page written')
