# IP 2026 assay cards for BP106T, grouped by titration type.
# Each card is placed in the matching Unit III section of the BP106T notes page.

def card(aid, name, formula, kind, rows, reaction, equiv, calc, why, limit):
    r = ''.join('<tr><th>%s</th><td>%s</td></tr>' % (k, v) for k, v in rows)
    return ('<div class="assay" id="ip-%s"><p class="atag">IP 2026 assay · %s</p>'
            '<h4>%s <span class="af">%s</span></h4>'
            '<div class="tw"><table class="atab">%s'
            '<tr><th>Reaction</th><td class="eqc">%s</td></tr>'
            '<tr><th>Equivalence</th><td><b>%s</b></td></tr>'
            '<tr><th>Calculation</th><td>%s</td></tr>'
            '<tr><th>Limit</th><td>%s</td></tr></table></div>'
            '<p class="awhy"><b>Why?</b> %s</p></div>') % (aid, kind, name, formula, r, reaction, equiv, calc, limit, why)


ACID_BASE = card('sodium-bicarbonate', 'Sodium bicarbonate', 'NaHCO₃ · Mol. wt. 84.0', 'acid–base (direct)', [
    ('Sample', 'Weigh 1.5 g, dissolve in 50.0 mL of carbon dioxide-free water'),
    ('Titrant', '1 M hydrochloric acid'),
    ('Indicator', '0.2 mL methyl orange solution: yellow → orange-red'),
], 'NaHCO₃ + HCl → NaCl + H₂O + CO₂↑',
 '1 mL of 1 M HCl ≡ 0.08401 g of NaHCO₃',
 '% NaHCO₃ = (V × 0.08401 × actual M / 1) × 100 / weight taken',
 'CO₂-free water is used so dissolved CO₂ does not add extra acid. Methyl orange (range 3.1–4.4) changes colour after all the CO₂ released has been driven off, giving a sharp end point; phenolphthalein would stop at the carbonic acid stage.',
 'Not less than 99.0% and not more than 101.0% of NaHCO₃') + card('sodium-bicarbonate-injection', 'Sodium bicarbonate injection', 'NaHCO₃', 'acid–base (direct)', [
    ('Sample', 'A volume of injection containing 1.4 g of sodium bicarbonate'),
    ('Titrant', '1 M hydrochloric acid'),
    ('Indicator', 'Methyl orange solution'),
], 'NaHCO₃ + HCl → NaCl + H₂O + CO₂↑',
 '1 mL of 1 M HCl ≡ 0.08401 g of NaHCO₃',
 '% of stated amount = (g found / g stated) × 100',
 'Same chemistry as the bulk drug; only the sample is measured by volume. Tablets are assayed the same way after powdering, but titrated with constant stirring and boiled near the end to expel CO₂ (see the tablet monograph).',
 '94.0% to 106.0% of the stated amount') + card('ammonium-chloride', 'Ammonium chloride', 'NH₄Cl · Mol. wt. 53.5', 'acid–base (formol titration)', [
    ('Sample', 'Dissolve 0.1 g in 20 mL of water'),
    ('Reagent', 'A mixture of 5 mL formaldehyde solution (previously neutralised to dilute phenolphthalein) and 20 mL water; wait 2 minutes'),
    ('Titrant', '0.1 M sodium hydroxide, added slowly'),
    ('Indicator', 'A further 0.2 mL dilute phenolphthalein: colourless → pink'),
], '4NH₄Cl + 6HCHO → (CH₂)₆N₄ (hexamine) + 4HCl + 6H₂O<br>HCl + NaOH → NaCl + H₂O',
 '1 mL of 0.1 M NaOH ≡ 0.005349 g of NH₄Cl',
 '% NH₄Cl = V × 0.005349 × (actual M / 0.1) × 100 / weight taken',
 'NH₄⁺ is too weak an acid (pKa 9.25) to titrate directly. Formaldehyde ties up the ammonia as hexamine and releases an equivalent amount of HCl, which is easily titrated. The formaldehyde is neutralised first because it usually contains formic acid.',
 'Not less than 99.0% and not more than 100.5% of NH₄Cl, dried basis')

PRECIP = card('sodium-chloride', 'Sodium chloride', 'NaCl · Mol. wt. 58.44', 'precipitation (argentometric)', [
    ('Sample', 'Dissolve 50 mg in 50.0 mL of water'),
    ('Titrant', '0.1 M silver nitrate'),
    ('End point', 'Potentiometric (silver electrode), method 2.4.25; carry out a blank titration'),
], 'NaCl + AgNO₃ → AgCl↓ (white) + NaNO₃',
 '1 mL of 0.1 M AgNO₃ ≡ 0.005844 g of NaCl',
 '% NaCl = (V − blank) × 0.005844 × (actual M / 0.1) × 100 / weight taken',
 'IP 2026 uses a potentiometric end point instead of an indicator: the potential jumps sharply when all Cl⁻ has precipitated. In practicals you may still meet Mohr\'s method (potassium chromate, red-brown Ag₂CrO₄ at the end point).',
 'Content limit is not on the page used here: check the full monograph')

COMPLEXO = card('calcium-gluconate', 'Calcium gluconate', 'C₁₂H₂₂O₁₄Ca·H₂O · Mol. wt. 448.4', 'complexometric (replacement)', [
    ('Sample', 'Weigh 0.5 g, dissolve in 50 mL of warm water and cool'),
    ('Added', '5.0 mL of 0.05 M magnesium sulphate and 10 mL of strong ammonia solution'),
    ('Titrant', '0.05 M disodium edetate'),
    ('Indicator', 'Mordant black II mixture (eriochrome black T): wine red → blue. Carry out a blank titration'),
], 'Ca²⁺ + H₂Y²⁻ → CaY²⁻ + 2H⁺',
 '1 mL of 0.05 M disodium edetate ≡ 0.02242 g of C₁₂H₂₂O₁₄Ca·H₂O',
 '% = (V − blank) × 0.02242 × (actual M / 0.05) × 100 / weight taken. The blank removes the EDTA used by the added Mg.',
 'Calcium gives a poor end point with mordant black II. The small amount of Mg²⁺ forms a sharp wine-red Mg–indicator complex; EDTA takes Ca first, then Mg, and the colour turns blue. Ammonia keeps the pH near 10.',
 'Content limit is not on the page used here: check the full monograph') + card('aluminium-hydroxide-gel', 'Aluminium hydroxide gel', 'expressed as Al₂O₃', 'complexometric (back titration)', [
    ('Sample', 'Dissolve 5.0 g in 3 mL hydrochloric acid by warming on a water-bath; cool below 20°, dilute to 100.0 mL with water'),
    ('Excess EDTA', 'To 20.0 mL add 40.0 mL of 0.05 M disodium edetate, 80 mL water and 0.15 mL methyl red; neutralise dropwise with 1 M NaOH'),
    ('Complexing', 'Warm on a water-bath for 30 minutes, then add 3 g of hexamine (buffer, about pH 5–6)'),
    ('Titrant', '0.05 M lead nitrate (back-titrates the leftover EDTA)'),
    ('Indicator', '0.5 mL xylenol orange: yellow → red-violet. Carry out a blank titration'),
], 'Al³⁺ + H₂Y²⁻ (excess) → AlY⁻ + 2H⁺<br>Leftover H₂Y²⁻ + Pb²⁺ → PbY²⁻ + 2H⁺',
 '1 mL of 0.05 M disodium edetate ≡ 0.002549 g of Al₂O₃',
 '% Al₂O₃ = (blank − V) × 0.002549 × (actual M / 0.05) × 100 / weight in 20 mL. Blank − sample = EDTA used by Al.',
 'Al³⁺ reacts slowly with EDTA and blocks (poisons) indicators, so excess EDTA is added, heated to complete complexation, and the surplus is titrated with lead nitrate. The dried aluminium hydroxide monograph uses the same method on 0.4 g dissolved in 3 mL HCl + 3 mL water.',
 '3.5% to 4.4% w/w of Al₂O₃')

REDOX = card('hydrogen-peroxide', 'Hydrogen peroxide solution (100 vol)', 'H₂O₂ · 27%', 'redox (permanganometry)', [
    ('Sample', 'Dilute about 1.0 g to 100.0 mL with water; take 10.0 mL'),
    ('Acid', '20 mL of 1 M sulphuric acid'),
    ('Titrant', '0.02 M potassium permanganate'),
    ('Indicator', 'Self-indicator: first permanent pale pink'),
], '2KMnO₄ + 5H₂O₂ + 3H₂SO₄ → K₂SO₄ + 2MnSO₄ + 5O₂↑ + 8H₂O',
 '1 mL of 0.02 M KMnO₄ ≡ 0.001701 g of H₂O₂ or 0.56 mL of oxygen',
 '% w/w H₂O₂ = V × 0.001701 × 10 (aliquot factor) × 100 / weight taken',
 'Here H₂O₂ acts as a reducing agent and is oxidised to O₂. Sulphuric acid is used, not HCl, because KMnO₄ would oxidise chloride to chlorine. 0.02 M KMnO₄ = 0.1 N (5 electrons).',
 '26.0% to 28.0% w/w of H₂O₂ (about 100 volumes of available oxygen)') + card('ferrous-sulphate', 'Ferrous sulphate', 'FeSO₄·7H₂O · Mol. wt. 278.0', 'redox (cerimetry)', [
    ('Medium', 'Dissolve 2.5 g sodium bicarbonate in 150 mL water + 10 mL sulphuric acid; wait until effervescence stops'),
    ('Sample', 'Add about 0.5 g, accurately weighed; shake gently to dissolve'),
    ('Titrant', '0.1 M ceric ammonium nitrate'),
    ('Indicator', '0.1 mL ferroin: red colour disappears (red → pale blue)'),
], 'Fe²⁺ + Ce⁴⁺ → Fe³⁺ + Ce³⁺',
 '1 mL of 0.1 M ceric ammonium nitrate ≡ 0.02780 g of FeSO₄·7H₂O',
 '% FeSO₄·7H₂O = V × 0.02780 × (actual M / 0.1) × 100 / weight taken',
 'The CO₂ released by bicarbonate pushes out air, so Fe²⁺ is not oxidised by oxygen before titration. Ce⁴⁺ is a one-electron oxidant and is stable in acid. Note: IP 2026 names ceric ammonium <b>nitrate</b> here.',
 'Content limit is not on the page used here: check the full monograph') + card('copper-sulphate', 'Copper sulphate', 'CuSO₄ (pentahydrate)', 'redox (iodometry)', [
    ('Sample', 'Transfer 0.65 g to a glass-stoppered flask; dissolve in 50 mL water'),
    ('Reagents', '4 mL of 6 M acetic acid and 3 g of potassium iodide'),
    ('Titrant', '0.1 M sodium thiosulphate'),
    ('Near the end', 'Add about 2 g potassium thiocyanate and 3 mL starch: blue → colourless (creamy white CuSCN). Carry out a blank titration'),
], '2CuSO₄ + 4KI → 2CuI↓ + I₂ + 2K₂SO₄<br>I₂ + 2Na₂S₂O₃ → 2NaI + Na₂S₄O₆',
 '1 mL of 0.1 M Na₂S₂O₃ ≡ 0.01596 g of CuSO₄',
 '% CuSO₄ = (V − blank) × 0.01596 × (actual M / 0.1) × 100 / weight taken (dried basis)',
 'Acetic acid gives a weakly acidic medium (strong acid would let air oxidise iodide). CuI adsorbs iodine; thiocyanate converts it to CuSCN, releasing the trapped iodine for a sharp end point. Starch is added late.',
 '98.5% to 100.5% of CuSO₄, dried basis') + card('chlorinated-lime', 'Chlorinated lime (bleaching powder)', 'Ca(ClO)₂ · Mol. wt. 143.0', 'redox (iodometry)', [
    ('Sample', 'Triturate 4 g with small amounts of water, dilute to 1000 mL; mix thoroughly; take 100 mL of the suspension'),
    ('Reagents', 'Add to 3 g potassium iodide in 100 mL water; acidify with 5 mL of 6 M acetic acid'),
    ('Titrant', '0.1 M sodium thiosulphate'),
    ('Indicator', '1 mL starch solution near the end point: blue → colourless'),
], 'OCl⁻ + 2I⁻ + 2H⁺ → I₂ + Cl⁻ + H₂O<br>I₂ + 2S₂O₃²⁻ → 2I⁻ + S₄O₆²⁻',
 '1 mL of 0.1 M Na₂S₂O₃ ≡ 0.003545 g of available chlorine',
 '% available chlorine = V × 0.003545 × 10 (aliquot factor) × 100 / weight taken',
 'The result is expressed as "available chlorine": the chlorine that liberates iodine from KI. The sample is a suspension, so it is mixed well before taking the 100 mL portion. Acetic acid is used to avoid releasing extra iodine from air oxidation.',
 'Not less than 30% w/w of available chlorine')

GLANCE_T = '''<div class="def" id="ip-assays"><b>IP 2026 assays in these notes</b>Each card below is placed in its titration section of this unit. Tap a name to jump to it.</div>
<table><tr><th>Compound</th><th>Type</th><th>Titrant</th><th>Indicator</th></tr>
<tr><td><a href="#ip-sodium-bicarbonate">Sodium bicarbonate</a> (and <a href="#ip-sodium-bicarbonate-injection">injection</a>)</td><td>Acid–base, direct</td><td>1 M HCl</td><td>Methyl orange</td></tr>
<tr><td><a href="#ip-ammonium-chloride">Ammonium chloride</a></td><td>Acid–base, formol</td><td>0.1 M NaOH</td><td>Phenolphthalein</td></tr>
<tr><td><a href="#ip-sodium-chloride">Sodium chloride</a></td><td>Precipitation</td><td>0.1 M AgNO₃</td><td>Potentiometric</td></tr>
<tr><td><a href="#ip-calcium-gluconate">Calcium gluconate</a></td><td>Complexometric, replacement</td><td>0.05 M EDTA</td><td>Mordant black II</td></tr>
<tr><td><a href="#ip-aluminium-hydroxide-gel">Aluminium hydroxide gel</a></td><td>Complexometric, back</td><td>0.05 M EDTA, back with 0.05 M Pb(NO₃)₂</td><td>Xylenol orange</td></tr>
<tr><td><a href="#ip-hydrogen-peroxide">Hydrogen peroxide</a></td><td>Permanganometry</td><td>0.02 M KMnO₄</td><td>Self</td></tr>
<tr><td><a href="#ip-ferrous-sulphate">Ferrous sulphate</a></td><td>Cerimetry</td><td>0.1 M ceric ammonium nitrate</td><td>Ferroin</td></tr>
<tr><td><a href="#ip-copper-sulphate">Copper sulphate</a></td><td>Iodometry</td><td>0.1 M Na₂S₂O₃</td><td>Starch (+ KSCN)</td></tr>
<tr><td><a href="#ip-chlorinated-lime">Chlorinated lime</a></td><td>Iodometry</td><td>0.1 M Na₂S₂O₃</td><td>Starch</td></tr></table>
<p class="tip"><b>General rule for "≡" factors:</b> g per mL = (Mol. wt. × molarity of titrant × mole ratio) / 1000. Example: NaHCO₃, 84.01 × 1 / 1000 = 0.08401 g. Multiply by actual molarity ÷ nominal molarity when the titrant factor is not exactly 1.</p>
'''

CSS = '''
.assay{border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:12px;padding:12px 16px;margin:16px 0;background:var(--card);max-width:76ch}
.assay h4{margin:2px 0 8px}.assay .af{font-weight:600;font-size:14px;color:var(--mute)}
.atag{margin:0;font-size:12px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--accent)}
.atab th{width:24%;text-align:left;vertical-align:top}.atab td.eqc{font-weight:600}
.awhy{margin:8px 0 0;font-size:15px}.awhy b{color:var(--accent)}
'''

def glance(prefix=''):
    return GLANCE_T.replace('href="#ip-', 'href="%s#ip-' % prefix)
