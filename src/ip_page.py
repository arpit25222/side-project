# Builds ip-assays/index.html: Indian Pharmacopoeia 2026 assays grouped by titration type.
import os
from notes import HEAD, nav2, SITE
from ip_assays import ACID_BASE, PRECIP, COMPLEXO, REDOX, glance, CSS

SECTIONS = [
 ('acid-base', 'Acid–base titrations', '#d97706',
  'The analyte is an acid or a base (or is turned into one) and is titrated with a standard acid or alkali. Choose the indicator by the pH at the equivalence point.',
  ACID_BASE),
 ('precipitation', 'Precipitation titrations', '#2563eb',
  'The analyte forms an insoluble salt with the titrant, usually Ag⁺ with a halide (argentometry). The end point is found with an indicator (Mohr, Volhard, Fajans) or potentiometrically.',
  PRECIP),
 ('complexometric', 'Complexometric titrations', '#7c3aed',
  'A metal ion forms a stable 1:1 complex with disodium EDTA. A metal-ion indicator changes colour when EDTA takes the last of the metal. Direct, back and replacement methods are used.',
  COMPLEXO),
 ('redox', 'Redox titrations', '#dc2626',
  'Electrons pass from a reducing agent to an oxidising agent. Covers permanganometry, cerimetry and iodometry (an oxidant liberates I₂ from KI, which is then titrated with thiosulphate).',
  REDOX),
]

css = CSS + '''
.ipsec{margin:34px 0 0}
.ipsec>h2{border-left:6px solid var(--c);padding-left:12px}
.ipsec>p.lead{max-width:76ch;color:var(--mute)}
.ipsec .assay{border-left-color:var(--c)}.ipsec .atag,.ipsec .awhy b{color:var(--c)}
.ipjump{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.ipjump a{border:1px solid var(--line);border-left:5px solid var(--c);border-radius:999px;padding:6px 14px;text-decoration:none;color:var(--ink);font-weight:600;font-size:15px}
'''

out = HEAD % ('IP 2026 assays', 'Indian Pharmacopoeia 2026 assays grouped by titration type: acid–base, precipitation, complexometric and redox.', '../', ':root{--accent:var(--inorg)}' + css)
out += nav2(1, 'IP Assays')
out += ('<header class="head"><span class="ccode">Indian Pharmacopoeia 2026</span><h1>IP Assays</h1>'
        '<p>Official assay methods from IP 2026, grouped by titration type. Each card gives the sample, reagents, titrant, indicator, reaction, equivalence factor, calculation, limit and the reason behind each step. Linked from BP106T notes.</p>'
        '<div class="ipjump">%s</div></header>\n<main>\n') % ''.join(
    '<a href="#%s" style="--c:%s">%s</a>' % (sid, c, t) for sid, t, c, _, _ in SECTIONS)
out += '<section class="ipsec" id="overview" style="--c:var(--inorg)"><h2>At a glance</h2>%s</section>\n' % glance().replace(
    'Each card below is placed in its titration section of this unit. Tap a name to jump to it.',
    'Tap a name to jump to its full assay card.').replace('IP 2026 assays in these notes', 'IP 2026 assays on this page').replace('<table>', '<div class="tw"><table>').replace('</table>\n<p class="tip">', '</table></div>\n<p class="tip">')
for sid, t, c, lead, cards in SECTIONS:
    out += '<section class="ipsec" id="%s" style="--c:%s"><h2>%s</h2><p class="lead">%s</p>%s</section>\n' % (sid, c, t, lead, cards)
out += ('</main>\n<footer class="foot">Compiled by Arpit Sharma from Indian Pharmacopoeia 2026 monographs, for study. '
        'Always follow the current official monograph in the lab.</footer>\n</body>\n</html>\n')
d = os.path.join(SITE, 'ip-assays'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w').write(out)
print('ip-assays written')
