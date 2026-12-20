import math, random
from notes import notes_page
from exam_qs import E106
from gen import chloride, iron, inorg_css
from plates_extra import sulphate, lead, heavy, modified, limit_css
from quizzes import Q106
from ip_assays import glance

# ---------------------------------------------------------------- plates
gutzeit = dict(id='gutzeit', short='Arsenic limit test',
 title='Limit test for arsenic (Gutzeit test)',
 sub='Arsenic is turned into arsine gas, which stains mercuric chloride paper.',
 steps=[
  'The sample solution goes into the Gutzeit bottle with stannated hydrochloric acid. A standard arsenic solution is set up the same way in a second apparatus.',
  'Potassium iodide and stannous chloride reduce any arsenate (As⁵⁺) to arsenite (As³⁺), which reacts more readily with hydrogen.',
  'Arsenic-free zinc is added. Zinc and HCl produce nascent hydrogen, which converts arsenic into arsine gas: As³⁺ → AsH₃↑.',
  'The gas rises through cotton wool soaked in lead acetate, which traps hydrogen sulphide. H₂S would otherwise also stain the paper.',
  'Arsine reaches the mercuric chloride paper and leaves a yellow to brown stain. After about 40 minutes, if the test stain is no deeper than the standard stain, the sample passes.'],
 key='Reagents: stannated HCl, KI, SnCl₂ (reduce As⁵⁺ → As³⁺), Zn (nascent hydrogen), lead acetate cotton (removes H₂S), HgCl₂ paper (detects AsH₃). Everything must be arsenic-free.',
 svg='''
<path d="M150 200 h120 v120 a10 10 0 0 1 -10 10 h-100 a10 10 0 0 1 -10 -10 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect id="gz-liq" x="154" y="240" width="112" height="86" fill="#d6ebf7"/>
<rect x="196" y="182" width="28" height="20" fill="var(--mute)" opacity=".5"/>
<rect x="202" y="50" width="16" height="134" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="204" y="110" width="12" height="44" fill="#fff" stroke="#ccc"/>
<text class="lbl" x="232" y="134">lead acetate cotton</text>
<rect x="186" y="40" width="48" height="10" fill="var(--mute)"/>
<rect id="gz-paper" x="194" y="30" width="32" height="10" fill="#f7f7f2" stroke="var(--mute)"/>
<text class="lbl" x="242" y="38">HgCl₂ paper</text>
<text class="lbl" x="160" y="350">Gutzeit bottle</text>
<g class="on1 off2" fill="#8a4fae" font-size="11" font-weight="700"><text x="170" y="290">As⁵⁺→As³⁺</text></g>
<g class="on2"><g fill="#9aa"><rect x="170" y="310" width="10" height="8"/><rect x="200" y="314" width="10" height="8"/><rect x="236" y="310" width="10" height="8"/></g>
<g fill="none" stroke="#fff" stroke-width="2"><circle class="up" cx="180" cy="300" r="4"/><circle class="up u2" cx="210" cy="300" r="4"/><circle class="up u3" cx="240" cy="300" r="4"/></g></g>
<g class="on2 off4" fill="#f08a24"><circle class="gas" cx="210" cy="170" r="3"/><circle class="gas u2" cx="210" cy="170" r="3"/></g>
<g class="on3" fill="#f08a24"><circle class="gas2" cx="210" cy="104" r="3"/><circle class="gas2 u2" cx="210" cy="104" r="3"/></g>
<g class="off1"><text class="lbl" x="350" y="120">Sample + stannated HCl</text><text class="lbl m" x="350" y="142">(standard As solution in a 2nd bottle)</text></g>
<g class="on1 off2"><text class="lbl" x="350" y="120">+ KI + SnCl₂</text><text class="big" x="350" y="160">As⁵⁺ → As³⁺</text></g>
<g class="on2 off3"><text class="lbl" x="350" y="120">+ arsenic-free zinc</text><text class="lbl" x="350" y="146">Zn + 2HCl → ZnCl₂ + 2[H]</text><text class="big" x="350" y="186">As³⁺ → AsH₃ ↑</text></g>
<g class="on3 off4"><text class="lbl" x="350" y="120">Lead acetate traps H₂S</text><text class="lbl m" x="350" y="142">so only arsine reaches the paper</text></g>
<g class="on4"><text class="lbl" x="350" y="120">Yellow–brown stain on paper</text><text class="lbl" x="350" y="146" style="fill:var(--inorg)">Test stain ≤ standard → passes</text></g>
''')

buffer = dict(id='buffer', short='Buffer action',
 title='How a buffer resists pH change',
 sub='Add the same acid and base to plain water and to an acetate buffer (100 mL each).',
 steps=[
  'Left: 100 mL of pure water, pH 7.0. Right: 100 mL of acetate buffer (0.1 M acetic acid + 0.1 M sodium acetate), pH 4.76.',
  'Add 1 mL of 1 M HCl to each. Water drops to pH 2.0. In the buffer, acetate ions mop up the H⁺ (CH₃COO⁻ + H⁺ → CH₃COOH), so the pH only falls to 4.67.',
  'Repeat with fresh beakers and add 1 mL of 1 M NaOH instead. Water jumps to pH 12.0. In the buffer, acetic acid neutralises the OH⁻ (CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O), so the pH only rises to 4.85.',
  'Henderson–Hasselbalch equation: pH = pKa + log([salt]/[acid]). Capacity is greatest when salt = acid, so a buffer works best within pKa ± 1.',
  'Blood uses the same idea: the bicarbonate buffer keeps HCO₃⁻ : H₂CO₃ near 20 : 1, so pH = 6.1 + log 20 = 7.4.'],
 key='A buffer is a weak acid with its salt (acidic buffer) or a weak base with its salt (basic buffer). Buffer capacity is the amount of acid or base it can take with a pH change of one unit.',
 svg='''
<path d="M50 90 h180 l-10 220 a8 8 0 0 1 -8 8 h-144 a8 8 0 0 1 -8 -8 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path id="bf-w" d="M58 150 h164 l-8 160 a6 6 0 0 1 -6 6 h-136 a6 6 0 0 1 -6 -6 z" fill="#5fbf6a"/>
<path d="M370 90 h180 l-10 220 a8 8 0 0 1 -8 8 h-144 a8 8 0 0 1 -8 -8 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path d="M378 150 h164 l-8 160 a6 6 0 0 1 -6 6 h-136 a6 6 0 0 1 -6 -6 z" fill="#f2a93b"/>
<text class="lbl" x="104" y="342">Water</text><text class="lbl" x="400" y="342">Acetate buffer</text>
<g class="on1 off2"><text class="lbl" x="66" y="60" style="fill:var(--patho)">+ 1 mL 1 M HCl</text><text class="lbl" x="386" y="60" style="fill:var(--patho)">+ 1 mL 1 M HCl</text></g>
<g class="on2 off3"><text class="lbl" x="66" y="60" style="fill:#3f63d6">+ 1 mL 1 M NaOH</text><text class="lbl" x="386" y="60" style="fill:#3f63d6">+ 1 mL 1 M NaOH</text></g>
<g font-family="Archivo,sans-serif" font-weight="800" font-size="26" fill="var(--ink)">
<text class="off1" x="90" y="230">pH 7.0</text><text class="on1 off2" x="90" y="230">pH 2.0</text><text class="on2 off3" x="84" y="230">pH 12.0</text><text class="on3" x="90" y="230">pH 7.0</text>
<text class="off1" x="400" y="230">pH 4.76</text><text class="on1 off2" x="400" y="230">pH 4.67</text><text class="on2 off3" x="400" y="230">pH 4.85</text><text class="on3" x="400" y="230">pH 4.76</text></g>
<g class="on1 off2"><text class="lbl" x="250" y="250" style="fill:var(--patho)">Δ −5.0</text><text class="lbl" x="566" y="250" style="fill:var(--inorg)">Δ −0.09</text></g>
<g class="on2 off3"><text class="lbl" x="250" y="250" style="fill:var(--patho)">Δ +5.0</text><text class="lbl" x="566" y="250" style="fill:var(--inorg)">Δ +0.09</text></g>
<g class="on3 off4"><rect x="180" y="12" width="300" height="34" rx="4" fill="var(--card)" stroke="var(--inorg)"/><text class="lbl" x="194" y="34">pH = pKa + log [salt] / [acid]</text></g>
<g class="on4"><rect x="180" y="12" width="300" height="34" rx="4" fill="var(--card)" stroke="var(--inorg)"/><text class="lbl" x="192" y="34">Blood: 6.1 + log (HCO₃⁻/H₂CO₃ = 20) = 7.4</text></g>
''')

def ph_at(v):
    na, nb, V = 2.5, v * 0.1, 25 + v
    if nb < na - 1e-9: return -math.log10((na - nb) / V)
    if abs(nb - na) < 1e-9: return 7.0
    return 14 + math.log10((nb - na) / V)
X = lambda v: 340 + v * 5.6
Y = lambda p: 320 - p * 20
def seg(a, b, n=40):
    pts = []
    for i in range(n + 1):
        v = a + (b - a) * i / n
        pts.append('%.1f,%.1f' % (X(v), Y(ph_at(v))))
    return 'M' + ' L'.join(pts)
curve1, curve2, curve3 = seg(0, 24.5), seg(24.5, 25.5, 60), seg(25.5, 50)

titration = dict(id='titration-curve', short='Titration curve',
 title='Acid–base titration curve and choice of indicator',
 sub='25 mL of 0.1 M HCl titrated with 0.1 M NaOH, with phenolphthalein in the flask.',
 steps=[
  '25 mL of 0.1 M HCl (a strong acid) is in the conical flask with a few drops of phenolphthalein. The pH is 1.0. The burette holds 0.1 M NaOH.',
  'As NaOH is added, H⁺ is neutralised (H⁺ + OH⁻ → H₂O) but the pH rises only slowly: at 24 mL it is still about 2.7.',
  'Near the equivalence point (25 mL) a single drop makes the pH jump from about 4 to about 10. For a strong acid and strong base the equivalence point is pH 7.',
  'Phenolphthalein changes from colourless to pink between pH 8.3 and 10, inside the jump, so the colour change marks the end point. Beyond it the pH levels off near 12.5.',
  'Choosing an indicator: its range must fall inside the steep jump. Strong acid–strong base: methyl orange or phenolphthalein. Weak acid–strong base (jump about 7–11): phenolphthalein. Strong acid–weak base (jump about 3–7): methyl orange or methyl red. Weak acid–weak base: no sharp jump, so no simple indicator works.'],
 key='Indicator ranges: methyl orange 3.1–4.4 (red → yellow), methyl red 4.2–6.3 (red → yellow), bromothymol blue 6.0–7.6 (yellow → blue), phenolphthalein 8.3–10.0 (colourless → pink).',
 svg='''
<rect x="70" y="20" width="16" height="150" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect id="tc-bur" x="72" y="30" width="12" height="138" fill="#dfe8ff"/>
<path d="M74 170 h8 l-2 16 h-4 z" fill="var(--mute)"/>
<circle class="drip on1 off4" cx="78" cy="196" r="3" fill="#7fa0ff"/>
<path d="M58 220 h40 v20 l40 70 a8 8 0 0 1 -7 12 h-106 a8 8 0 0 1 -7 -12 l40 -70 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path id="tc-fl" d="M30 280 h96 l18 30 a6 6 0 0 1 -5 9 h-122 a6 6 0 0 1 -5 -9 z" fill="#eef3f6"/>
<text class="lbl" x="104" y="60">0.1 M NaOH</text><text class="lbl" x="150" y="296">0.1 M HCl</text><text class="lbl m" x="150" y="314">+ phenolphthalein</text>
<g class="on4"><rect x="340" y="''' + '%.0f' % Y(4.4) + '''" width="280" height="''' + '%.0f' % (Y(3.1) - Y(4.4)) + '''" fill="#e9455a" fill-opacity=".18"/><text class="lbl" x="500" y="''' + '%.0f' % (Y(3.75) + 4) + '''" style="fill:#c0303f">methyl orange</text>
<rect x="340" y="''' + '%.0f' % Y(10) + '''" width="280" height="''' + '%.0f' % (Y(8.3) - Y(10)) + '''" fill="#d04fa0" fill-opacity=".18"/><text class="lbl" x="500" y="''' + '%.0f' % (Y(9.15) + 4) + '''" style="fill:#a8307a">phenolphthalein</text></g>
<line x1="340" y1="40" x2="340" y2="320" stroke="var(--ink)" stroke-width="2"/><line x1="340" y1="320" x2="620" y2="320" stroke="var(--ink)" stroke-width="2"/>
''' + ''.join('<text class="lbl m" x="318" y="%.0f">%d</text>' % (Y(p) + 4, p) for p in (0, 7, 14)) + '''
''' + ''.join('<text class="lbl m" x="%.0f" y="338">%d</text>' % (X(v) - 6, v) for v in (0, 25, 50)) + '''
<text class="lbl m" x="440" y="356">Volume of NaOH (mL)</text><text class="lbl m" x="300" y="30">pH</text>
<line x1="''' + '%.0f' % X(25) + '''" y1="40" x2="''' + '%.0f' % X(25) + '''" y2="320" stroke="var(--mute)" stroke-dasharray="4 4"/>
<g fill="none" stroke="var(--inorg)" stroke-width="3" stroke-linejoin="round">
<path class="on1" d="''' + curve1 + '''"/><path class="on2" d="''' + curve2 + '''"/><path class="on3" d="''' + curve3 + '''"/></g>
<circle cx="''' + '%.0f' % X(0) + '''" cy="''' + '%.0f' % Y(1) + '''" r="5" fill="var(--inorg)"/>
<g class="on2"><circle cx="''' + '%.0f' % X(25) + '''" cy="''' + '%.0f' % Y(7) + '''" r="5" fill="var(--ink)"/><text class="lbl" x="''' + '%.0f' % (X(25) + 10) + '''" y="''' + '%.0f' % (Y(7) + 4) + '''">equivalence, pH 7</text></g>
''')

random.seed(4)
idx = list(range(64)); random.shuffle(idx)
grp = {}
for k, i in enumerate(idx):
    grp[i] = 1 if k < 32 else 2 if k < 48 else 3 if k < 56 else 4 if k < 60 else 0
dots = ''.join('<circle class="%s" cx="%d" cy="%d" r="9"/>' % ('hd%d' % grp[i] if grp[i] else 'hd0', 50 + (i % 8) * 30, 70 + (i // 8) * 30) for i in range(64))
hx = lambda t: 360 + t * 10
hy = lambda a: 300 - a * 2.2
halflife = dict(id='half-life', short='Radioactive half-life',
 title='Half-life of technetium-99m',
 sub='64 Tc-99m nuclei; grey dots have decayed. One step = one half-life (6 hours).',
 steps=[
  'Start: 64 nuclei of technetium-99m, the most widely used diagnostic radioisotope. It emits 140 keV gamma rays, ideal for gamma-camera imaging, and has a half-life of about 6 hours.',
  'After 6 hours (one half-life) half have decayed: 32 remain and activity is 50%.',
  'After 12 hours: 16 remain (25%).',
  'After 18 hours: 8 remain (12.5%).',
  'After 24 hours: 4 remain (6.25%). Short half-life means a low radiation dose to the patient, and waste can simply be stored until it decays (about 10 half-lives) before disposal.'],
 key='Activity after n half-lives = A₀ × (½)ⁿ. Decay constant λ = 0.693 / t½. Units: becquerel (1 decay per second); 1 curie = 3.7 × 10¹⁰ Bq.',
 svg='''<g fill="var(--inorg)">''' + dots + '''</g>
<text class="lbl m" x="40" y="40">Tc-99m nuclei</text>
<line x1="360" y1="80" x2="360" y2="300" stroke="var(--ink)" stroke-width="2"/><line x1="360" y1="300" x2="620" y2="300" stroke="var(--ink)" stroke-width="2"/>
<text class="lbl m" x="318" y="84">100%</text><text class="lbl m" x="330" y="304">0</text>
''' + ''.join('<text class="lbl m" x="%d" y="320">%dh</text>' % (hx(t) - 8, t) for t in (0, 6, 12, 18, 24)) + '''
<text class="lbl m" x="440" y="344">Time (hours)</text>
<path d="M''' + ' L'.join('%.1f,%.1f' % (hx(t / 4), hy(100 * 0.5 ** (t / 24))) for t in range(0, 97)) + '''" fill="none" stroke="var(--line)" stroke-width="2" stroke-dasharray="4 4"/>
''' + ''.join('<g class="%s"><circle cx="%.0f" cy="%.0f" r="6" fill="var(--inorg)"/><text class="lbl" x="%.0f" y="%.0f">%s</text></g>' % ('on%d' % n if n else 'on0', hx(6 * n), hy(100 * 0.5 ** n), hx(6 * n) + 8, hy(100 * 0.5 ** n) - 8, ['64', '32', '16', '8', '4'][n]) for n in range(5)) + '''
''')

css = '''
.gas{animation:gas 1.6s linear infinite}.gas2{animation:gas2 1.6s linear infinite}
.u2{animation-delay:.6s}.u3{animation-delay:1.2s}
@keyframes gas{from{transform:translateY(20px);opacity:0}30%{opacity:1}to{transform:translateY(-50px);opacity:0}}
@keyframes gas2{from{transform:translateY(0);opacity:1}to{transform:translateY(-60px);opacity:0}}
.up{animation:up 1.6s ease-in infinite}
@keyframes up{from{transform:translateY(0);opacity:1}to{transform:translateY(-60px);opacity:0}}
.drip{animation:drip 1.1s ease-in infinite}
@keyframes drip{from{transform:translateY(0)}to{transform:translateY(60px)}}
.s4 #gz-paper{fill:#e2b33a}
.s1 #bf-w{fill:#e9455a}.s2 #bf-w{fill:#6a4fc8}.s3 #bf-w{fill:#5fbf6a}
.s3 #tc-fl{fill:#f4a7d3}
#tc-bur{transform-box:fill-box;transform-origin:bottom;transition:transform 1s}
.s1 #tc-bur{transform:scaleY(.75)}.s2 #tc-bur{transform:scaleY(.6)}.s3 #tc-bur{transform:scaleY(.45)}
.stage svg.s1 .hd1,.stage svg.s2 .hd2,.stage svg.s3 .hd3,.stage svg.s4 .hd4{fill:var(--line)}
'''

# ---------------------------------------------------------------- notes
U1 = '''
<h3>Introduction to pharmaceutical analysis</h3>
<p>Pharmaceutical analysis identifies a substance (<b>qualitative</b>) and measures how much is present (<b>quantitative</b>) to ensure the identity, purity, strength and quality of drugs.</p>
<table><tr><th>Technique</th><th>Examples</th></tr>
<tr><td>Chemical (classical) methods</td><td>Titrimetric (volumetric): acid–base, non-aqueous, precipitation, complexometric, redox. Gravimetric: weighing a precipitate</td></tr>
<tr><td>Instrumental methods</td><td>UV–visible spectroscopy, IR, HPLC, GC, potentiometry, conductometry, flame photometry</td></tr>
<tr><td>Biological methods</td><td>Bioassays and microbiological assays (antibiotics, vitamins)</td></tr></table>

<h3>Methods of expressing strength of solutions</h3>
<table><tr><th>Term</th><th>Definition</th></tr>
<tr><td>Molarity (M)</td><td>Moles of solute per litre of solution</td></tr>
<tr><td>Normality (N)</td><td>Gram equivalents of solute per litre of solution (N = M × n-factor)</td></tr>
<tr><td>Molality (m)</td><td>Moles of solute per kg of solvent (independent of temperature)</td></tr>
<tr><td>Percentage</td><td>% w/w (g in 100 g), % w/v (g in 100 mL), % v/v (mL in 100 mL)</td></tr>
<tr><td>Parts per million (ppm)</td><td>mg per litre (or µg per g); used for impurity limits</td></tr>
<tr><td>Mole fraction</td><td>Moles of one component / total moles</td></tr></table>
<p class="eq">Moles = mass (g) / molar mass · Molarity = moles / volume (L) · M₁V₁ = M₂V₂</p>

<h3>Primary and secondary standards</h3>
<p>A <b>primary standard</b> is a substance pure and stable enough to make a solution of exactly known concentration by direct weighing. Requirements: high purity (99.9%+), stable in air (not hygroscopic, not oxidised, no CO₂ absorption), easy to dry, high molecular weight (smaller weighing error), soluble, reacts stoichiometrically and fast.</p>
<table><tr><th>Titration</th><th>Primary standard</th></tr>
<tr><td>Acid–base</td><td>Potassium hydrogen phthalate (for bases), anhydrous sodium carbonate and borax (for acids)</td></tr>
<tr><td>Redox</td><td>Potassium dichromate, oxalic acid / sodium oxalate, arsenic trioxide, potassium iodate</td></tr>
<tr><td>Precipitation</td><td>Sodium chloride, silver nitrate</td></tr>
<tr><td>Complexometric</td><td>Zinc metal, calcium carbonate</td></tr></table>
<p>A <b>secondary standard</b> is a solution whose concentration is found by standardising it against a primary standard, because the substance itself is not pure or stable enough: NaOH (absorbs CO₂ and moisture), HCl, KMnO₄, sodium thiosulphate, disodium EDTA, perchloric acid.</p>

<h3>Errors</h3>
<table><tr><th>Type</th><th>Features</th><th>Examples</th></tr>
<tr><td>Determinate (systematic)</td><td>Definite cause, same direction, can be found and corrected; affect accuracy</td><td>Instrumental (uncalibrated burette or balance), method (wrong indicator, side reactions, incomplete reaction), personal (colour blindness, parallax, bias), reagent (impure chemicals)</td></tr>
<tr><td>Indeterminate (random)</td><td>No identifiable cause; vary both ways; affect precision; reduced by repeating</td><td>Small fluctuations in temperature, reading the last drop</td></tr>
<tr><td>Gross errors</td><td>Blunders</td><td>Spilling, wrong calculation, wrong reagent</td></tr></table>
<p><b>Minimising errors:</b> calibrate apparatus, run a blank determination, control determination with a standard, use an independent method, parallel (replicate) determinations, standard addition, use pure reagents and proper technique.</p>
<p><b>Accuracy</b> = closeness to the true value (expressed as absolute or relative error). <b>Precision</b> = closeness of repeated results to each other (expressed as standard deviation, relative standard deviation). Results can be precise but not accurate if a systematic error is present.</p>
<p><b>Significant figures:</b> all non-zero digits count; zeros between digits count; leading zeros do not (0.0052 has 2); trailing zeros after a decimal point count (2.50 has 3). In multiplication and division, keep as many significant figures as the least precise value; in addition and subtraction, as many decimal places as the least precise value.</p>

<h3>Impurities in pharmaceuticals</h3>
<div class="def"><b>Definition</b>An impurity is any component of a drug substance or product that is not the drug itself or an intended excipient.</div>
<p><b>Types:</b> organic impurities (starting materials, intermediates, by-products, degradation products), inorganic impurities (reagents, catalysts, heavy metals, inorganic salts, filter aids), residual solvents (ICH Q3C classes 1–3) and elemental impurities (ICH Q3D).</p>
<p><b>Sources:</b></p>
<ul><li><b>Raw materials</b>: impure starting materials (rock salt contains Ca²⁺ and Mg²⁺).</li>
<li><b>Manufacturing process</b>: reagents (lead, arsenic from H₂SO₄), solvents, intermediates, reaction vessels (iron, copper, lead from equipment), atmospheric contamination (dust, CO₂, H₂S), cross-contamination.</li>
<li><b>Storage</b>: chemical instability (oxidation, hydrolysis, light), physical changes (efflorescence, deliquescence), reaction with the container, temperature.</li>
<li>Also deliberate adulteration.</li></ul>
<p><b>Regulatory importance:</b> impurities can be toxic (arsenic, lead), reduce potency, change physical properties, speed up degradation or cause allergic reactions. Pharmacopoeias set limits, and ICH guidelines Q3A/Q3B (organic), Q3C (solvents) and Q3D (elements) set thresholds for reporting, identifying and qualifying them.</p>

<h3>Limit tests</h3>
<p>Semi-quantitative tests that check an impurity is <b>below a prescribed limit</b>. The test solution is compared with a standard containing the maximum permitted amount, under identical conditions (Nessler cylinders, same volumes, same time).</p>
<table><tr><th>Test</th><th>Principle and reagents</th><th>Observation</th></tr>
<tr><td>Chloride</td><td>Cl⁻ + AgNO₃ → AgCl in dilute nitric acid</td><td>Opalescence (turbidity)</td></tr>
<tr><td>Sulphate</td><td>SO₄²⁻ + BaCl₂ → BaSO₄ in dilute HCl, using barium sulphate reagent (BaCl₂ with a little sulphate and alcohol to seed fine, uniform particles)</td><td>Turbidity</td></tr>
<tr><td>Iron</td><td>Citric acid (stops Fe(OH)₃ precipitating), thioglycollic acid (reduces Fe³⁺ → Fe²⁺), ammonia (alkaline)</td><td>Purple ferrous thioglycollate</td></tr>
<tr><td>Arsenic (Gutzeit)</td><td>As → AsH₃ with Zn + HCl (nascent hydrogen); KI and SnCl₂ reduce As⁵⁺ to As³⁺; lead acetate cotton removes H₂S</td><td>Yellow–brown stain on HgCl₂ paper</td></tr>
<tr><td>Lead</td><td>Dithizone in chloroform forms lead dithizonate in alkaline medium (ammonium citrate, potassium cyanide to mask other metals, hydroxylamine to keep iron reduced)</td><td>Violet / red colour in the chloroform layer</td></tr>
<tr><td>Heavy metals</td><td>Metals (Pb, Cu, Hg, Bi, Sb, Sn, Cd) react with H₂S from thioacetamide at pH about 3.5 (acetate buffer); compared with a lead standard</td><td>Brown–black colour of metal sulphides</td></tr></table>
<p><b>Why nitric acid in the chloride test?</b> It prevents silver precipitating as carbonate or oxide; HCl or H₂SO₄ cannot be used because they would add chloride or sulphate.</p>
<p><b>Modified limit tests for chloride and sulphate</b> are used when the substance itself interferes: when it is coloured, insoluble, reacts with the reagent, or forms a precipitate in the test conditions. The sample is first treated to remove the interference, for example by neutralising alkaline salts and carbonates with extra acid, removing colour (potassium permanganate is decolourised by reduction with ethanol and filtered), or precipitating and filtering out the interfering ion, before the standard procedure is applied. Follow the individual monograph.</p>
<h4>Animations of every limit test</h4>
{{plate:chloride}}
{{plate:sulphate}}
{{plate:iron}}
{{plate:gutzeit}}
{{plate:lead}}
{{plate:heavy-metals}}
{{plate:modified-limit}}
'''

U2 = '''
<h3>Acids and bases</h3>
<table><tr><th>Theory</th><th>Acid</th><th>Base</th></tr>
<tr><td>Arrhenius</td><td>Gives H⁺ in water</td><td>Gives OH⁻ in water</td></tr>
<tr><td>Brønsted–Lowry</td><td>Proton (H⁺) donor</td><td>Proton acceptor; each acid has a conjugate base</td></tr>
<tr><td>Lewis</td><td>Electron-pair acceptor (BF₃, AlCl₃)</td><td>Electron-pair donor (NH₃)</td></tr></table>

<h3>pH scale and its significance</h3>
<p class="eq">pH = −log[H⁺] · pOH = −log[OH⁻] · pH + pOH = 14 (at 25 °C)</p>
<p>pH below 7 is acidic, 7 is neutral and above 7 is basic. Each unit is a tenfold change in [H⁺].</p>
<p><b>Significance in pharmacy:</b> drug stability (many drugs hydrolyse at extreme pH), solubility and absorption (pH-partition theory: weak acids are absorbed better in acidic stomach, weak bases in the intestine), patient comfort (eye drops near pH 7.4; injections near blood pH 7.35–7.45), preservative efficacy, and body fluids (gastric juice 1–3, urine 4.5–8).</p>

<h3>Buffers</h3>
<div class="def"><b>Definition</b>A buffer is a solution that resists change in pH when small amounts of acid or base are added, or when it is diluted.</div>
<ul><li><b>Acidic buffer</b>: weak acid + its salt with a strong base, e.g. acetic acid + sodium acetate (pH about 3.7–5.7).</li>
<li><b>Basic buffer</b>: weak base + its salt with a strong acid, e.g. ammonium hydroxide + ammonium chloride (pH about 8.3–10.3).</li></ul>
<p><b>Buffer equation (Henderson–Hasselbalch):</b></p>
<p class="eq">Acidic buffer: pH = pKa + log ([salt] / [acid])</p>
<p class="eq">Basic buffer: pOH = pKb + log ([salt] / [base]) and pH = 14 − pOH</p>
<h4>Worked examples</h4>
<ol><li>0.1 M acetic acid + 0.1 M sodium acetate (pKa 4.76): pH = 4.76 + log(0.1/0.1) = <b>4.76</b>.</li>
<li>0.1 M acetic acid + 0.2 M sodium acetate: pH = 4.76 + log 2 = 4.76 + 0.30 = <b>5.06</b>.</li>
<li>0.1 M NH₄OH + 0.1 M NH₄Cl (pKb 4.75): pOH = 4.75, pH = 14 − 4.75 = <b>9.25</b>.</li></ol>
<p><b>Buffer capacity</b> (β) is the moles of strong acid or base needed to change the pH of 1 litre of buffer by one unit. It is highest when [salt] = [acid] and increases with total concentration.</p>
<p><b>Pharmaceutical buffers:</b> phosphate (pH about 6–8, injections and eye drops), borate (eye preparations), citrate, acetate.</p>
{{plate:buffer}}

<h3>Isotonicity</h3>
<p>Solutions with the same osmotic pressure as body fluids (0.9% w/v NaCl) are <b>isotonic</b>. <b>Hypotonic</b> solutions make RBCs swell and burst (haemolysis); <b>hypertonic</b> solutions make them shrink (crenation). Blood and tears freeze at −0.52 °C.</p>
<h4>Methods of adjusting tonicity</h4>
<ul><li><b>Freezing point (cryoscopic) method:</b> amount of adjusting substance needed (% w/v)
<p class="eq">W = (0.52 − a) / b</p>
where a = freezing point depression of the unadjusted drug solution and b = freezing point depression of a 1% solution of the adjusting substance (0.576 °C for NaCl).</li>
<li><b>Sodium chloride equivalent (E) method:</b> E is the grams of NaCl that have the same osmotic effect as 1 g of the drug. NaCl to add = 0.9 g per 100 mL − (grams of drug × E).</li>
<li>Others: White–Vincent and Sprowls methods (volume of water that makes the drug isotonic), and molecular concentration methods.</li></ul>
<p><b>Example:</b> make 100 mL of 1% ephedrine sulphate isotonic (a for 1% = 0.13 °C). W = (0.52 − 0.13) / 0.576 = <b>0.68 g NaCl</b>.</p>
<p><b>Applications:</b> IV fluids must be isotonic or near it (0.9% NaCl, 5% dextrose) to prevent haemolysis and pain; large-volume hypertonic fluids are given slowly into large veins. Eye drops should be isotonic (the eye tolerates about 0.7–1.5% NaCl equivalent) to avoid irritation and tearing.</p>

<h3>Major extracellular and intracellular electrolytes</h3>
<table><tr><th>Ion</th><th>Main location; normal level</th><th>Functions</th></tr>
<tr><td>Na⁺</td><td>ECF; 135–145 mmol/L</td><td>ECF volume and osmotic pressure, nerve and muscle action potentials</td></tr>
<tr><td>K⁺</td><td>ICF (about 150 mmol/L); plasma 3.5–5.0 mmol/L</td><td>Resting membrane potential, heart rhythm, muscle function, acid–base balance</td></tr>
<tr><td>Ca²⁺</td><td>Bones (99%); plasma 8.5–10.5 mg/dL</td><td>Bone and teeth, clotting, muscle contraction, nerve transmission, hormone release</td></tr>
<tr><td>Mg²⁺</td><td>ICF, bones</td><td>Cofactor for enzymes (ATP), nerve and muscle function</td></tr>
<tr><td>Cl⁻</td><td>ECF; 98–106 mmol/L</td><td>Osmotic balance, gastric HCl, chloride shift</td></tr>
<tr><td>HCO₃⁻</td><td>ECF; 22–28 mmol/L</td><td>Main blood buffer</td></tr>
<tr><td>HPO₄²⁻</td><td>ICF, bones</td><td>Bone, ATP and nucleic acids, intracellular buffer</td></tr></table>

<h3>Electrolytes used in replacement therapy</h3>
<table><tr><th>Compound</th><th>Uses and notes</th></tr>
<tr><td>Sodium chloride (NaCl)</td><td>Normal saline 0.9% for dehydration, sodium depletion, vehicle for IV drugs; hypertonic saline for severe hyponatraemia; nasal drops. Assay: Mohr's or Volhard's method; IP 2026 titrates with AgNO₃ potentiometrically (<a href="../../ip-assays/index.html#ip-sodium-chloride">IP 2026 assay</a>)</td></tr>
<tr><td>Potassium chloride (KCl)</td><td>Hypokalaemia (from diuretics, vomiting, diarrhoea). Oral (slow-release) or IV only after dilution and given slowly; never as an IV push, because a bolus can stop the heart</td></tr>
<tr><td>Calcium chloride (CaCl₂)</td><td>Acute hypocalcaemia and tetany, hyperkalaemia (protects the heart), calcium-channel blocker overdose. Very irritant IV; calcium gluconate is preferred</td></tr>
<tr><td>Oral rehydration salts (ORS)</td><td>Dehydration from diarrhoea</td></tr></table>
<h4>WHO low-osmolarity ORS (per litre of water)</h4>
<table><tr><th>Ingredient</th><th>g/L</th><th>Role</th></tr>
<tr><td>Sodium chloride</td><td>2.6</td><td>Replaces Na⁺ and Cl⁻</td></tr>
<tr><td>Glucose, anhydrous</td><td>13.5</td><td>Drives Na⁺ and water absorption via SGLT1</td></tr>
<tr><td>Potassium chloride</td><td>1.5</td><td>Replaces K⁺</td></tr>
<tr><td>Trisodium citrate, dihydrate</td><td>2.9</td><td>Corrects acidosis</td></tr></table>
<p>Total osmolarity 245 mOsm/L (Na⁺ 75, glucose 75, K⁺ 20, Cl⁻ 65, citrate 10 mmol/L). ORS works because glucose-coupled sodium transport in the gut keeps working during diarrhoea.</p>

<h3>Physiological acid–base balance</h3>
<p>Blood pH is held at 7.35–7.45 by three lines of defence:</p>
<ol><li><b>Chemical buffers</b> (seconds): bicarbonate–carbonic acid (main ECF buffer), phosphate (ICF and urine), proteins and haemoglobin.</li>
<li><b>Lungs</b> (minutes): CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻; faster breathing removes CO₂ and raises pH.</li>
<li><b>Kidneys</b> (hours to days): excrete H⁺ and reabsorb or generate HCO₃⁻.</li></ol>
<table><tr><th>Disorder</th><th>Primary change</th><th>Common causes</th></tr>
<tr><td>Metabolic acidosis</td><td>HCO₃⁻ ↓</td><td>Diabetic ketoacidosis, kidney failure, diarrhoea, lactic acidosis</td></tr>
<tr><td>Metabolic alkalosis</td><td>HCO₃⁻ ↑</td><td>Vomiting, excess antacid (NaHCO₃), diuretics</td></tr>
<tr><td>Respiratory acidosis</td><td>pCO₂ ↑</td><td>Hypoventilation: COPD, opioid overdose</td></tr>
<tr><td>Respiratory alkalosis</td><td>pCO₂ ↓</td><td>Hyperventilation: anxiety, high altitude</td></tr></table>
'''

U3 = '''
<h3>Acid–base titrations</h3>
<h4>Theories of acid–base indicators</h4>
<ul><li><b>Ostwald's theory:</b> an indicator is a weak acid (HIn) or weak base whose un-ionised and ionised forms have different colours. HIn ⇌ H⁺ + In⁻. In acid the equilibrium shifts left (acid colour); in alkali it shifts right (base colour). Colour change range is about pKIn ± 1.</li>
<li><b>Quinonoid theory:</b> the colour change comes from a structural change between a benzenoid form (colourless or lightly coloured) and a quinonoid form (intensely coloured). Phenolphthalein turns pink when it changes to the quinonoid form in alkali.</li></ul>
<h4>Classification of acid–base titrations</h4>
<ul><li>By method: direct titration, back titration (for volatile, insoluble or slowly reacting substances, e.g. ammonia, calcium carbonate), and titration in non-aqueous media.</li>
<li>By strength: strong acid–strong base, strong acid–weak base, weak acid–strong base, weak acid–weak base, and very weak acids or bases.</li></ul>
<table><tr><th>Titration</th><th>pH at equivalence</th><th>Jump</th><th>Indicator</th></tr>
<tr><td>Strong acid–strong base (HCl–NaOH)</td><td>7</td><td>About 3–11</td><td>Methyl orange, methyl red, phenolphthalein</td></tr>
<tr><td>Weak acid–strong base (acetic acid–NaOH)</td><td>Above 7 (about 8.7)</td><td>About 7–11</td><td>Phenolphthalein</td></tr>
<tr><td>Strong acid–weak base (HCl–NH₃)</td><td>Below 7 (about 5.3)</td><td>About 3–7</td><td>Methyl orange, methyl red</td></tr>
<tr><td>Weak acid–weak base</td><td>Near 7</td><td>No sharp jump</td><td>Mixed indicators or potentiometric end point</td></tr></table>
<p><b>Very weak acids</b> (boric acid, Ka about 10⁻¹⁰) give no usable end point in water. Adding glycerin or mannitol forms a stronger complex acid that can be titrated with NaOH using phenolphthalein. Very weak bases are titrated in non-aqueous solvents.</p>
{{plate:titration-curve}}
<h4>Preparation and standardisation of titrants</h4>
<ul><li><b>1 M NaOH:</b> dissolve about 42 g NaOH in CO₂-free water to 1 L (prepared roughly, since NaOH is hygroscopic). Standardise with potassium hydrogen phthalate using phenolphthalein. KHC₈H₄O₄ + NaOH → KNaC₈H₄O₄ + H₂O.</li>
<li><b>1 M HCl:</b> dilute about 85 mL of concentrated HCl to 1 L. Standardise with anhydrous sodium carbonate using methyl orange. Na₂CO₃ + 2HCl → 2NaCl + H₂O + CO₂.</li></ul>
<h4>Assay of ammonium hydroxide (strong ammonia solution)</h4>
<p>Ammonia is volatile, so a <b>back titration</b> is used: a weighed sample is added to a measured excess of 1 M HCl (NH₃ + HCl → NH₄Cl), and the unreacted HCl is titrated with 1 M NaOH using methyl red. Ammonia reacted = HCl taken − HCl left over (1 mL 1 M HCl ≡ 0.01703 g NH₃).</p>

<h3>Non-aqueous titrations</h3>
<p>Used for very weak acids or bases, and for substances insoluble in water, because water competes as a weak acid and weak base and blurs the end point.</p>
<table><tr><th>Solvent type</th><th>Nature</th><th>Examples</th></tr>
<tr><td>Protophilic (basic)</td><td>Accept protons; enhance acidity of weak acids</td><td>Pyridine, ethylenediamine, liquid ammonia, dimethylformamide</td></tr>
<tr><td>Protogenic (acidic)</td><td>Donate protons; enhance basicity of weak bases</td><td>Glacial acetic acid, formic acid</td></tr>
<tr><td>Amphiprotic</td><td>Both</td><td>Water, alcohols, acetic acid</td></tr>
<tr><td>Aprotic (inert)</td><td>Neither; used as diluents</td><td>Benzene, toluene, chloroform, carbon tetrachloride, dioxane</td></tr></table>
<p><b>Levelling effect:</b> in a strongly basic or acidic solvent, acids or bases of different strengths appear equally strong (HClO₄ and HCl are both "strong" in water). <b>Differentiating effect:</b> in a less basic solvent such as glacial acetic acid their strengths can be told apart, and perchloric acid becomes the strongest.</p>
<table><tr><th></th><th>Acidimetry (titrating weak bases)</th><th>Alkalimetry (titrating weak acids)</th></tr>
<tr><td>Titrant</td><td>0.1 M perchloric acid in glacial acetic acid (acetic anhydride added to remove water)</td><td>0.1 M sodium, potassium or lithium methoxide in toluene–methanol; tetrabutylammonium hydroxide</td></tr>
<tr><td>Standardised with</td><td>Potassium hydrogen phthalate</td><td>Benzoic acid</td></tr>
<tr><td>Solvent</td><td>Glacial acetic acid</td><td>Dimethylformamide, pyridine</td></tr>
<tr><td>Indicator</td><td>Crystal violet (violet → blue-green), oracet blue, 1-naphtholbenzein</td><td>Thymol blue, azo violet</td></tr>
<tr><td>Examples</td><td>Amines, alkaloids, salts of organic acids, sodium benzoate</td><td>Phenols, barbiturates, sulphonamides</td></tr></table>
<p>Salts of amines such as hydrochlorides are first treated with mercuric acetate to replace the halide with acetate, which can then be titrated.</p>
<h4>Estimation of sodium benzoate</h4>
<p>Sodium benzoate behaves as a weak base in glacial acetic acid. Dissolve the sample in anhydrous glacial acetic acid (warm if needed), titrate with 0.1 M perchloric acid using crystal violet or 1-naphtholbenzein (or a potentiometric end point). C₆H₅COONa + HClO₄ → C₆H₅COOH + NaClO₄. 1 mL of 0.1 M HClO₄ ≡ 0.01441 g of C₇H₅NaO₂.</p>

<h3>Precipitation titrations and gravimetry</h3>
<table><tr><th>Method</th><th>Principle</th><th>Indicator and end point</th></tr>
<tr><td>Mohr's (direct)</td><td>Cl⁻ or Br⁻ titrated with AgNO₃ in neutral or slightly alkaline medium (pH 6.5–10)</td><td>Potassium chromate; first excess Ag⁺ forms red-brown Ag₂CrO₄</td></tr>
<tr><td>Volhard's (back titration)</td><td>Excess standard AgNO₃ is added to the halide in nitric acid; leftover Ag⁺ titrated with ammonium thiocyanate</td><td>Ferric ammonium sulphate; red [Fe(SCN)]²⁺</td></tr>
<tr><td>Modified Volhard's</td><td>For chloride: AgCl is more soluble than AgSCN and reacts with thiocyanate, giving a fading end point. AgCl is filtered off, or coated with nitrobenzene or dibutyl phthalate, before titrating</td><td>Same as Volhard's</td></tr>
<tr><td>Fajans (adsorption indicator)</td><td>Charged indicator dye adsorbs on the precipitate surface after the equivalence point</td><td>Fluorescein, dichlorofluorescein, eosin; colour change on the precipitate (to pink)</td></tr></table>
<h4>Gravimetric analysis</h4>
<p>The analyte is converted into a pure, stable, insoluble compound of known composition, which is weighed. Steps: (1) preparation of the solution, (2) precipitation (slowly, from hot dilute solution, with stirring, for large pure crystals), (3) digestion (standing hot so small particles dissolve and larger ones grow; less co-precipitation), (4) filtration, (5) washing, (6) drying or ignition to constant weight, (7) weighing and calculation using the gravimetric factor.</p>
<p><b>Estimation as barium sulphate:</b> the sulphate (or barium) solution is acidified with dilute HCl, heated to boiling, and hot barium chloride (or sulphuric acid) is added slowly with stirring: Ba²⁺ + SO₄²⁻ → BaSO₄↓. The precipitate is digested, filtered through ashless filter paper, washed free of chloride, ignited (about 800 °C) and weighed as BaSO₄.</p>
<p class="eq">Mass of SO₄²⁻ = mass of BaSO₄ × (96.06 / 233.39) = mass of BaSO₄ × 0.4116</p>

<h3>Complexometric titrations</h3>
<p>A metal ion reacts with a ligand to form a stable, soluble complex. <b>Disodium EDTA</b> (ethylenediaminetetraacetic acid) is a hexadentate chelating agent that forms 1:1 complexes with almost all metal ions, whatever their charge.</p>
<p><b>Classification:</b> direct titration (Mg²⁺, Zn²⁺), back titration (excess EDTA, back-titrated with Mg or Zn; for Al³⁺ or insoluble samples), replacement titration (metal displaces Mg from Mg–EDTA; used when the metal–indicator end point is poor), indirect titration (anions such as sulphate, by precipitating them with a measured metal ion).</p>
<p><b>Metal ion indicators</b> are dyes that form a coloured complex with the metal that is weaker than the metal–EDTA complex. At the end point EDTA takes the metal and the free indicator colour appears.</p>
<table><tr><th>Indicator</th><th>Use</th><th>Colour change</th></tr>
<tr><td>Eriochrome black T (mordant black II)</td><td>Mg, Zn, Ca (with Mg) at pH 10</td><td>Wine red → blue</td></tr>
<tr><td>Murexide</td><td>Ca, Ni, Cu</td><td>Pink → purple (for Ca)</td></tr>
<tr><td>Calcon / Patton–Reeder</td><td>Ca at pH 12–13 (Mg precipitated)</td><td>Pink → blue</td></tr>
<tr><td>Xylenol orange</td><td>Bi, Pb, Zn in acid</td><td>Red → yellow</td></tr></table>
<p><b>Masking</b> makes an interfering metal unable to react: cyanide masks Zn, Cu, Ni, Co, Cd, Hg; triethanolamine masks Al, Fe, Mn; fluoride masks Al. <b>Demasking</b> frees a masked metal: formaldehyde releases Zn from its cyanide complex.</p>
<p><b>Preparation and standardisation of 0.05 M disodium EDTA:</b> dissolve about 18.6 g of disodium EDTA dihydrate in water to 1 L. Standardise against zinc (or calcium carbonate) dissolved in acid, using ammonia–ammonium chloride buffer (pH 10) and eriochrome black T, wine red → blue.</p>
<p><b>Assay of magnesium sulphate:</b> dissolve in water, add ammonia–ammonium chloride buffer (pH 10) and eriochrome black T, titrate with 0.05 M EDTA from wine red to blue (direct titration).</p>
<p><b>Assay of calcium gluconate</b> (<a href=\"../../ip-assays/index.html#ip-calcium-gluconate\">full IP 2026 assay</a>): dissolve in warm water, add a small known quantity of magnesium sulphate (Ca gives a weak end point with eriochrome black T), buffer to pH 10 and titrate with 0.05 M EDTA to blue; the Mg added is allowed for by a blank (replacement principle).</p>

<h3>Redox titrations</h3>
<p><b>Oxidation</b> = loss of electrons (gain of oxygen, loss of hydrogen, increase in oxidation number). <b>Reduction</b> = gain of electrons. An oxidising agent is itself reduced. Mnemonic: "OIL RIG".</p>
<table><tr><th>Type</th><th>Titrant and reaction</th><th>Indicator</th><th>Uses</th></tr>
<tr><td>Permanganometry</td><td>KMnO₄ in dilute H₂SO₄: MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O. Standardised with oxalic acid or sodium oxalate at 60–70 °C</td><td>Self-indicator (first permanent pink)</td><td>Hydrogen peroxide, ferrous sulphate, oxalates</td></tr>
<tr><td>Cerimetry</td><td>Ceric ammonium sulphate: Ce⁴⁺ + e⁻ → Ce³⁺; stable, can be used in HCl, single-electron change</td><td>Ferroin (red → pale blue)</td><td>Ferrous salts, paracetamol</td></tr>
<tr><td>Iodimetry (direct)</td><td>Standard iodine solution titrates reducing agents: I₂ + 2e⁻ → 2I⁻</td><td>Starch (blue appears)</td><td>Ascorbic acid, sodium thiosulphate, arsenic trioxide</td></tr>
<tr><td>Iodometry (indirect)</td><td>An oxidising agent liberates I₂ from excess KI; the I₂ is titrated with sodium thiosulphate: I₂ + 2S₂O₃²⁻ → 2I⁻ + S₄O₆²⁻</td><td>Starch, added near the end point (blue disappears)</td><td>Copper sulphate, chlorinated lime, hydrogen peroxide, potassium dichromate</td></tr>
<tr><td>Potassium iodate titrations</td><td>KIO₃ in strong HCl (Andrews' titration): IO₃⁻ is reduced to iodine monochloride (ICl)</td><td>Disappearance of violet iodine colour from a chloroform layer</td><td>Iodides, hydrazine, ascorbic acid</td></tr></table>
<p>Starch is added late in iodometry because a strong starch–iodine complex forms at high iodine concentration and releases iodine slowly, giving an error.</p>
'''

IPA = '../../ip-assays/index.html'
U3 = glance(IPA).replace('Each card below is placed in its titration section of this unit. Tap a name to jump to it.', 'Full step-by-step IP 2026 assays (sample, reagents, reaction, ≡ factor, calculation and the reason for each step) are on the separate <a href="../../ip-assays/index.html">IP Assays page</a>. Tap a name to open it.') + U3

U4 = '''
<h3>Gastrointestinal agents</h3>
<h4>Acidifiers</h4>
<ul><li><b>Dilute hydrochloric acid</b> (about 10% w/v HCl): for achlorhydria and hypochlorhydria, taken well diluted through a straw (it damages tooth enamel).</li>
<li><b>Sodium acid phosphate</b> (sodium dihydrogen phosphate, NaH₂PO₄): urinary acidifier and, in larger doses, a saline laxative; also a buffer component.</li></ul>
<h4>Antacids</h4>
<p>Weak bases that neutralise gastric HCl, used in hyperacidity, heartburn, gastritis and peptic ulcer.</p>
<p><b>Ideal properties:</b> not absorbed (non-systemic, so no alkalosis); acts quickly and lasts long; neutralises enough acid but does not raise pH above about 4–5 (no acid rebound); no CO₂ release (no belching or distension); no laxative or constipating effect; palatable, inexpensive; does not interfere with other drugs or nutrients.</p>
<p><b>Combinations:</b> magnesium salts (fast, laxative) with aluminium salts (slow, constipating) balance both speed and bowel effects, e.g. aluminium hydroxide + magnesium hydroxide, often with simethicone for gas.</p>
<table><tr><th>Antacid</th><th>Properties and uses</th></tr>
<tr><td>Sodium bicarbonate (NaHCO₃)</td><td>Systemic, fast, short-acting. NaHCO₃ + HCl → NaCl + H₂O + CO₂↑. Releases CO₂ (belching), can cause metabolic alkalosis and sodium overload. Also used to alkalinise urine and treat metabolic acidosis. Assay: acid–base titration with HCl, methyl orange (<a href="../../ip-assays/index.html#ip-sodium-bicarbonate">IP 2026 assay</a>)</td></tr>
<tr><td>Aluminium hydroxide gel</td><td>Non-systemic, slow, prolonged action, constipating; astringent and demulcent. Al(OH)₃ + 3HCl → AlCl₃ + 3H₂O. Binds phosphate, so used in hyperphosphataemia of kidney failure; long use may cause phosphate depletion. Prepared by reacting an aluminium salt (potash alum) with sodium carbonate. Assay: complexometric (back titration with EDTA; <a href="../../ip-assays/index.html#ip-aluminium-hydroxide-gel">IP 2026 assay</a>)</td></tr></table>
<p>See the <a href="../../inorganic-chemistry/index.html#antacid">antacid neutralisation animation</a>.</p>
<h4>Agents that promote bowel movement (saline and osmotic laxatives)</h4>
<table><tr><th>Compound</th><th>Notes</th></tr>
<tr><td>Magnesium hydroxide (milk of magnesia)</td><td>Antacid in small doses; osmotic laxative in larger doses (poorly absorbed Mg²⁺ holds water in the gut)</td></tr>
<tr><td>Sodium orthophosphate (disodium hydrogen phosphate)</td><td>Saline purgative, given orally or as an enema for bowel cleansing</td></tr>
<tr><td>Sodium potassium tartrate (Rochelle salt)</td><td>Saline cathartic; also an ingredient of Fehling's solution B</td></tr>
<tr><td>Magnesium trisilicate</td><td>Mainly a slow, long-acting antacid; forms gelatinous silica that protects the ulcer surface; the magnesium gives a mild laxative effect</td></tr></table>

<h3>Antimicrobials</h3>
<p><b>Mechanisms:</b> oxidation of cell components (KMnO₄, H₂O₂), halogenation of proteins (iodine, chlorine), protein precipitation (heavy metals, astringents), and disruption of cell membranes.</p>
<p><b>Classification:</b> oxidising agents (potassium permanganate, hydrogen peroxide, sodium perborate), halogens and their compounds (iodine, chlorinated lime, sodium hypochlorite), acids (boric acid), and metals (silver nitrate, mercury compounds).</p>
<table><tr><th>Compound</th><th>Properties and uses</th></tr>
<tr><td>Potassium permanganate (KMnO₄)</td><td>Purple crystals; strong oxidiser that releases nascent oxygen. Dilute solutions (about 1:5,000–1:10,000) for wounds, ulcers, fungal skin infections, gargles; formerly a gastric lavage agent in some poisonings. Strong solutions are caustic</td></tr>
<tr><td>Boric acid (H₃BO₃)</td><td>Very weak acid and mild antiseptic; eye wash and dusting powders. Toxic if absorbed through broken skin or in infants</td></tr>
<tr><td>Hydrogen peroxide (H₂O₂)</td><td>6% w/v ("20 volume", releases 20 times its volume of O₂). Catalase in tissues releases O₂, and the foaming cleans wounds and removes debris; ear drops, mouthwash, bleaching. Assay: permanganometry (<a href="../../ip-assays/index.html#ip-hydrogen-peroxide">IP 2026 assay</a>). Stored in cool, dark, amber bottles with a stabiliser</td></tr>
<tr><td>Chlorinated lime (bleaching powder)</td><td>Mixture with calcium hypochlorite, roughly Ca(OCl)Cl; contains not less than 30% available chlorine. Releases hypochlorous acid; disinfects drinking water, swimming pools, faeces and drains. Assay: iodometry, liberated iodine titrated with sodium thiosulphate (<a href="../../ip-assays/index.html#ip-chlorinated-lime">IP 2026 assay</a>)</td></tr>
<tr><td>Iodine and its preparations</td><td>Broad-spectrum (bacteria, fungi, viruses, spores). Iodine is poorly soluble in water, so potassium iodide is added to form soluble KI₃. Preparations: weak iodine solution (tincture, about 2% iodine + 2.5% KI in alcohol) for skin antisepsis; Lugol's solution (aqueous iodine solution, 5% iodine + 10% KI) used before thyroid surgery; povidone-iodine, an iodophor that releases iodine slowly with less staining and irritation</td></tr></table>

<h3>Radiopharmaceuticals</h3>
<p><b>Radioactivity</b> is the spontaneous emission of radiation by unstable nuclei. <b>Isotopes</b> have the same atomic number but different mass numbers; radioactive ones are radioisotopes.</p>
<table><tr><th>Radiation</th><th>Nature</th><th>Penetration</th></tr>
<tr><td>Alpha (α)</td><td>Helium nucleus (2 protons + 2 neutrons)</td><td>Lowest; stopped by paper or skin; dangerous inside the body</td></tr>
<tr><td>Beta (β)</td><td>Electron (β⁻) or positron (β⁺)</td><td>Moderate; stopped by a few mm of aluminium or plastic</td></tr>
<tr><td>Gamma (γ)</td><td>Electromagnetic radiation</td><td>Highest; needs lead or concrete; used in imaging</td></tr></table>
<p><b>Half-life</b> (t½) is the time for half the radioactive nuclei to decay. Units: becquerel (Bq, 1 disintegration per second) and curie (Ci = 3.7 × 10¹⁰ Bq); absorbed dose in gray (Gy), dose equivalent in sievert (Sv).</p>
{{plate:half-life}}
<table><tr><th>Radioisotope</th><th>Emission, t½</th><th>Applications</th></tr>
<tr><td>Sodium iodide I-131</td><td>β and γ; about 8 days</td><td>Treatment of hyperthyroidism and thyroid cancer (β destroys thyroid tissue); thyroid function studies</td></tr>
<tr><td>Technetium-99m</td><td>γ (140 keV); about 6 hours</td><td>Most widely used diagnostic agent: bone, heart, brain, thyroid, kidney and lung scans; obtained from a molybdenum-99 generator</td></tr>
<tr><td>Cobalt-60</td><td>γ (and β); about 5.27 years</td><td>External-beam radiotherapy of cancer; sterilisation of medical devices; B12 absorption studies use other cobalt isotopes</td></tr>
<tr><td>Phosphorus-32</td><td>β; about 14.3 days</td><td>Polycythaemia vera, some leukaemias, bone metastasis pain; research tracer</td></tr></table>
<p><b>Safe handling, storage and disposal:</b></p>
<ul><li>Follow the ALARA principle (as low as reasonably achievable) using <b>time</b> (minimise exposure), <b>distance</b> (intensity falls with the square of distance; use tongs) and <b>shielding</b> (lead containers, lead-glass screens, syringe shields).</li>
<li>Work in designated, labelled areas with the radiation symbol; wear gloves, lab coats and personal dosimeters (film badges, TLD badges); monitor work areas for contamination; no eating or drinking.</li>
<li>Store in shielded containers, in locked areas, with records of receipt, use and disposal.</li>
<li>Disposal: short-lived waste is stored until it decays (about 10 half-lives) and then disposed of as normal waste; other waste is diluted and discharged within limits, or returned to the supplier, as authorised.</li>
<li>In India, the Atomic Energy Regulatory Board (AERB) licenses and regulates radiopharmaceutical use under the Atomic Energy Act.</li></ul>
'''

U5 = '''
<h3>Expectorants</h3>
<p>Drugs that increase the volume and reduce the viscosity of respiratory secretions so they can be coughed up.</p>
<ul><li><b>Potassium iodide (KI):</b> secreted into the bronchial glands and increases thin, watery secretion (direct action). Also used in hyperthyroidism before surgery, as a source of iodine, and to protect the thyroid in radiation emergencies. Long use causes iodism (metallic taste, rash, salivary gland swelling).</li>
<li><b>Ammonium chloride (NH₄Cl):</b> reflex expectorant; irritates the gastric mucosa and reflexly increases bronchial secretion. Also a systemic and urinary acidifier (used in metabolic alkalosis). Assay: formol titration (formaldehyde liberates acid, titrated with NaOH) or by Volhard's method for chloride (<a href="../../ip-assays/index.html#ip-ammonium-chloride">IP 2026 assay</a>). Avoid in liver or kidney failure.</li></ul>

<h3>Emetics</h3>
<p>Drugs that cause vomiting, once used to empty the stomach after poisoning (now rarely used).</p>
<ul><li><b>Copper sulphate (CuSO₄·5H₂O):</b> acts locally by irritating the gastric mucosa. Toxic if not vomited; also used as an antidote for phosphorus poisoning, an astringent and a fungicide. Assay: iodometry (<a href="../../ip-assays/index.html#ip-copper-sulphate">IP 2026 assay</a>).</li>
<li><b>Sodium potassium tartrate</b> is listed in the syllabus here; note that the classical tartrate emetic is <b>antimony potassium tartrate</b> (tartar emetic), while sodium potassium tartrate (Rochelle salt) is mainly a saline laxative.</li></ul>

<h3>Haematinics</h3>
<p>Substances that promote haemoglobin and RBC formation, used in iron-deficiency anaemia.</p>
<table><tr><th>Compound</th><th>Notes</th></tr>
<tr><td>Ferrous sulphate (FeSO₄·7H₂O)</td><td>Cheapest and most common oral iron, about 20% elemental iron (dried ferrous sulphate about 30%). Pale bluish-green crystals that oxidise in moist air to brownish ferric salts, so they are stored in airtight containers. Assay: cerimetry with ceric ammonium nitrate in IP 2026, ferroin indicator (<a href="../../ip-assays/index.html#ip-ferrous-sulphate">IP 2026 assay</a>); older texts use ceric ammonium sulphate or KMnO₄</td></tr>
<tr><td>Ferrous gluconate</td><td>About 12% elemental iron; better tolerated by the stomach, so used when ferrous sulphate upsets the patient</td></tr></table>
<p><b>Counselling points:</b> best absorbed on an empty stomach, but can be taken with food if it upsets the stomach; vitamin C improves absorption; tea, coffee, milk, antacids and calcium reduce it; separate from tetracyclines and fluoroquinolones; stools turn black; side effects include nausea, constipation and abdominal pain. Iron overdose in children is dangerous (antidote: desferrioxamine).</p>

<h3>Poisons and antidotes</h3>
<div class="def"><b>Definitions</b>A <b>poison</b> is any substance that causes harm or death when it enters the body in a sufficient amount. An <b>antidote</b> is a substance that counteracts the effect of a poison.</div>
<table><tr><th>Type of antidote</th><th>How it works</th><th>Examples</th></tr>
<tr><td>Physical (mechanical)</td><td>Adsorbs or coats the poison, preventing absorption</td><td>Activated charcoal; demulcents (milk, egg white)</td></tr>
<tr><td>Chemical</td><td>Reacts with the poison to form a harmless or insoluble product</td><td>Sodium thiosulphate for cyanide; KMnO₄ oxidises alkaloids; dilute acids or bases neutralise alkalis or acids</td></tr>
<tr><td>Physiological (pharmacological)</td><td>Produces the opposite effect at the receptor or system level</td><td>Atropine for organophosphates, naloxone for opioids, flumazenil for benzodiazepines</td></tr>
<tr><td>Chelating agents</td><td>Bind metal ions into stable, excretable complexes</td><td>Dimercaprol (BAL) for arsenic and mercury, calcium disodium EDTA for lead, desferrioxamine for iron, penicillamine for copper</td></tr>
<tr><td>Universal antidote (historical)</td><td>Mixture of activated charcoal, magnesium oxide and tannic acid (2:1:1)</td><td>No longer recommended</td></tr></table>
<h4>Sodium thiosulphate (Na₂S₂O₃·5H₂O)</h4>
<ul><li><b>Cyanide poisoning:</b> given IV, usually after sodium nitrite. Nitrite converts some haemoglobin to methaemoglobin, which binds cyanide; thiosulphate is the sulphur donor for the enzyme rhodanese, which converts cyanide into much less toxic thiocyanate (CN⁻ + S₂O₃²⁻ → SCN⁻ + SO₃²⁻), excreted in urine.</li>
<li>Other uses: iodine poisoning (reduces iodine to iodide), topical treatment of tinea versicolor, preventing cisplatin kidney toxicity, and as the titrant in iodometry.</li></ul>
'''

notes_page('bp106t', 'BP106T', 'Pharmaceutical Inorganic and Analytical Chemistry',
 'Exam-ready notes for all five units, with animations for every limit test (chloride, sulphate, iron, arsenic, lead, heavy metals, modified tests), buffer action, the acid–base titration curve and radioactive half-life.',
 [('Pharmaceutical analysis, errors and impurities; limit tests', '7 hours', U1),
  ('Acids, bases and buffers; isotonicity; electrolytes', '8 hours', U2),
  ('Acid–base, non-aqueous, precipitation, complexometric and redox titrations', '14 hours', U3),
  ('Gastrointestinal agents, antimicrobials and radiopharmaceuticals', '10 hours', U4),
  ('Expectorants, emetics, haematinics, poisons and antidotes', '6 hours', U5)],
 [chloride, sulphate, iron, gutzeit, lead, heavy, modified, buffer, titration, halflife], css + inorg_css + limit_css, accent='var(--inorg)', quiz=Q106, exam=E106)
