import random
_r = random.Random(7)
from notes import notes_page
from exam_qs import E102
from quizzes import Q102

# ---------------------------------------------------------------- plates
geo = dict(id='geometric-dilution', short='Geometric dilution',
 title='Geometric dilution: mixing a potent drug evenly',
 sub='1 g of a potent drug mixed into 15 g of lactose to make 16 g of uniform powder.',
 steps=[
  'Start with 1 g of a potent drug (red) and 15 g of diluent such as lactose (white). Tipping it all in at once would leave pockets of drug.',
  'Mix the drug with an equal amount of diluent (1 g) by trituration in the mortar. The mixture is now 2 g.',
  'Add diluent equal in amount to the mixture already in the mortar (2 g) and triturate again: 4 g.',
  'Add another equal amount (4 g) and mix: 8 g.',
  'Add the remaining 8 g and mix: 16 g of powder in which every portion contains the same proportion of drug. Each step at most doubles the bulk.'],
 key='Geometric dilution (doubling up) is used whenever a small amount of a potent drug, a colour or a flavour must be spread evenly through a large amount of diluent.',
 svg='''
<ellipse cx="220" cy="300" rx="140" ry="18" fill="var(--line)"/>
<path d="M90 170 h260 a130 130 0 0 1 -260 0 z" fill="var(--card)" stroke="var(--mute)" stroke-width="3"/>
<ellipse cx="220" cy="170" rx="130" ry="16" fill="var(--soft)" stroke="var(--mute)" stroke-width="3"/>
<g id="gd-heap"><ellipse cx="220" cy="228" rx="32" ry="16" fill="#e9455a"/></g>
<line x1="330" y1="60" x2="250" y2="210" stroke="var(--mute)" stroke-width="16" stroke-linecap="round"/>
<text class="lbl" x="150" y="350">Mortar and pestle</text>
<g id="gd-pile"><path d="M440 300 l70 -110 l70 110 z" fill="#f4f4ef" stroke="var(--mute)"/></g>
<text class="lbl" x="456" y="330">Lactose left</text>
<g font-family="Archivo,sans-serif" font-weight="800" font-size="22" fill="var(--ink)">
<text class="off1" x="420" y="80">1 g drug</text><text class="on1 off2" x="420" y="80">2 g mix</text><text class="on2 off3" x="420" y="80">4 g mix</text><text class="on3 off4" x="420" y="80">8 g mix</text><text class="on4" x="420" y="80">16 g mix</text></g>
<g class="lbl" style="fill:var(--mute)"><text class="off1" x="420" y="106">15 g lactose waiting</text><text class="on1 off2" x="420" y="106">+1 g lactose · 14 left</text><text class="on2 off3" x="420" y="106">+2 g lactose · 12 left</text><text class="on3 off4" x="420" y="106">+4 g lactose · 8 left</text><text class="on4" x="420" y="106">+8 g lactose · 0 left</text></g>
''')

tablet = dict(id='wet-granulation', short='Tablet making',
 title='Making tablets by wet granulation',
 sub='The classic route from powder to compressed tablet.',
 steps=[
  'Weighing and dry mixing: the drug is sifted and blended with diluent (lactose, microcrystalline cellulose) and part of the disintegrant (starch).',
  'Wet massing and granulation: binder solution (starch paste, PVP) is added to form a damp mass, which is pressed through a screen to form wet granules.',
  'Drying: granules are dried in a tray dryer or fluidised-bed dryer to the right moisture content.',
  'Sizing: dried granules are passed through a smaller screen to break lumps and give a uniform size for good flow.',
  'Lubrication: lubricant (magnesium stearate), glidant (colloidal silica, talc) and the rest of the disintegrant are blended in briefly.',
  'Compression: granules flow into the die, the upper and lower punches compress them, and the tablet is ejected. Tablets are then tested for weight, hardness, friability, disintegration and dissolution.'],
 key='Three methods: wet granulation (most common; for poorly flowing, poorly compressible drugs), dry granulation by slugging or roller compaction (for moisture- or heat-sensitive drugs) and direct compression (fewest steps; needs good-flowing, compressible materials).',
 svg='''
''' + ''.join('<g><rect class="tb%d" x="%d" y="16" width="96" height="40" rx="6" fill="var(--card)" stroke="var(--line)" stroke-width="2"/><text class="lbl" x="%d" y="41">%s</text></g>' % (i, 10 + i * 104, 20 + i * 104, t) for i, t in enumerate(['Mixing', 'Granulating', 'Drying', 'Sizing', 'Lubricating', 'Compressing'])) + '''
<g class="off1"><g fill="#f4f4ef" stroke="var(--mute)"><circle cx="250" cy="230" r="70"/></g>
<g fill="#e9455a">''' + ''.join('<circle cx="%d" cy="%d" r="5"/>' % (250 + dx, 230 + dy) for dx, dy in ((-30, -20), (10, -40), (30, 10), (-20, 30), (0, 0), (40, -20), (-45, 5))) + '''</g>
<text class="lbl" x="350" y="200">drug + diluent + disintegrant</text></g>
<g class="on1 off2"><g fill="#e8c9a0" stroke="#b58a50">''' + ''.join('<rect x="%d" y="%d" width="22" height="18" rx="7"/>' % (190 + (k % 5) * 26, 190 + (k // 5) * 24) for k in range(15)) + '''</g>
<path d="M300 120 v40" stroke="#5a8fd6" stroke-width="6"/><circle class="drip" cx="300" cy="170" r="5" fill="#5a8fd6"/>
<text class="lbl" x="350" y="200">+ binder solution → wet granules</text></g>
<g class="on2 off3"><rect x="170" y="240" width="160" height="14" fill="var(--mute)"/><g fill="#e8c9a0">''' + ''.join('<rect x="%d" y="226" width="18" height="14" rx="6"/>' % (178 + k * 22) for k in range(7)) + '''</g>
<g fill="none" stroke="#e9455a" stroke-width="2"><path class="bob" d="M190 210 q6 -10 0 -20 q-6 -10 0 -20"/><path class="bob" d="M250 210 q6 -10 0 -20 q-6 -10 0 -20"/><path class="bob" d="M310 210 q6 -10 0 -20 q-6 -10 0 -20"/></g>
<text class="lbl" x="350" y="200">tray or fluidised-bed dryer</text></g>
<g class="on3 off4"><path d="M170 180 h160 l-30 40 h-100 z" fill="none" stroke="var(--mute)" stroke-width="3"/><g stroke="var(--mute)">''' + ''.join('<line x1="%d" y1="220" x2="%d" y2="226"/>' % (x, x) for x in range(206, 300, 12)) + '''</g>
<g fill="#e8c9a0">''' + ''.join('<circle class="drip" cx="%d" cy="236" r="5"/>' % x for x in (214, 238, 262, 286)) + '''</g>
<text class="lbl" x="350" y="200">uniform granule size → good flow</text></g>
<g class="on4 off5"><g fill="#e8c9a0" stroke="#b58a50">''' + ''.join('<circle cx="%d" cy="%d" r="11"/>' % (200 + (k % 5) * 26, 210 + (k // 5) * 26) for k in range(10)) + '''</g>
<g fill="var(--mute)">''' + ''.join('<circle cx="%d" cy="%d" r="2.5"/>' % (195 + (k % 6) * 24, 200 + (k // 6) * 22) for k in range(18)) + '''</g>
<text class="lbl" x="350" y="200">+ Mg stearate, talc / silica</text></g>
<g class="on5"><rect x="190" y="200" width="120" height="80" fill="var(--mute)" opacity=".5"/><rect x="226" y="200" width="48" height="80" fill="var(--soft)"/>
<g id="tb-up" class="press"><rect x="230" y="80" width="40" height="110" fill="var(--ink)" opacity=".75"/></g>
<rect x="230" y="262" width="40" height="70" fill="var(--ink)" opacity=".75"/>
<rect class="tabl" x="232" y="246" width="36" height="14" rx="6" fill="#fff" stroke="var(--mute)"/>
<text class="lbl" x="290" y="120">upper punch</text><text class="lbl" x="320" y="244">die</text><text class="lbl" x="290" y="330">lower punch</text>
<text class="lbl" x="350" y="200">compress → eject tablet</text></g>
''')

susp = dict(id='suspension', short='Suspensions',
 title='Flocculated vs deflocculated suspensions',
 sub='Same drug, same vehicle: watch how the particles settle and redisperse.',
 steps=[
  'Both suspensions have just been shaken, so the particles are evenly distributed.',
  'Deflocculated (left): separate tiny particles settle slowly and the liquid stays cloudy. Flocculated (right): particles form loose clusters (flocs) that settle quickly, leaving a clear liquid above and a large, fluffy sediment.',
  'After long storage the deflocculated particles pack tightly into a hard cake at the bottom (caking). The flocculated sediment stays loose and bulky.',
  'On shaking, the flocculated sediment redisperses easily and the dose is uniform. The caked deflocculated suspension is very hard to redisperse.',
  'So suspensions are usually made partly flocculated (controlled flocculation) with electrolytes, surfactants or polymers, plus a suspending agent to slow settling.'],
 key='Stokes\' law: v = 2r²(ρs − ρl)g / 9η. Settling slows with smaller particles (r), closer densities, and higher viscosity (η), which is why suspending agents such as tragacanth, methylcellulose and xanthan gum are added.',
 svg='''
<rect x="110" y="40" width="110" height="270" rx="8" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="400" y="40" width="110" height="270" rx="8" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect class="on1 off2" x="114" y="44" width="102" height="200" fill="#c9ced6" opacity=".55"/>
<g id="su-d" fill="var(--pharm)">''' + ''.join('<circle cx="%d" cy="%d" r="3"/>' % (122 + _r.random() * 92, 54 + _r.random() * 250) for k in range(70)) + '''</g>
<g id="su-f" fill="var(--pharm)">''' + ''.join('<g>' + ''.join('<circle cx="%d" cy="%d" r="3"/>' % (cx + dx, cy + dy) for dx, dy in ((0, 0), (6, 2), (3, 6), (-5, 4), (-2, -5), (7, -4))) + '</g>' for cx, cy in ((420, 60), (470, 80), (440, 110), (490, 140), (425, 160), (460, 190), (430, 220), (485, 240), (450, 270), (420, 290), (490, 290))) + '''</g>
<text class="lbl" x="104" y="336">Deflocculated</text><text class="lbl" x="404" y="336">Flocculated</text>
<text class="lbl on1 off2" x="230" y="120" style="fill:var(--mute)">cloudy</text><text class="lbl on1 off3" x="520" y="120" style="fill:var(--inorg)">clear</text>
<text class="lbl on2 off4" x="230" y="300" style="fill:var(--patho)">hard cake</text><text class="lbl on2 off3" x="520" y="250" style="fill:var(--inorg)">loose, bulky</text>
<text class="lbl on3 off4" x="520" y="180" style="fill:var(--inorg)">redisperses</text>
<g class="on3 off4"><path d="M300 60 q20 20 0 40 q-20 20 0 40" fill="none" stroke="var(--ink)" stroke-width="2"/><text class="lbl" x="276" y="54">shake</text></g>
''')

emul = dict(id='emulsion', short='Emulsion tests',
 title='Emulsion types and how to identify them',
 sub='Oil-in-water (O/W) on the left, water-in-oil (W/O) on the right.',
 steps=[
  'O/W emulsion: oil droplets dispersed in water, which is the continuous phase (milk, most creams for internal use). W/O emulsion: water droplets dispersed in oil (butter, cold cream).',
  'Dilution test: add water. The O/W emulsion mixes smoothly because water is its continuous phase; in the W/O emulsion the added water stays separate.',
  'Dye test: add a water-soluble dye such as amaranth. The whole field turns red in the O/W emulsion; in the W/O emulsion only the droplets are red. Sudan III (oil-soluble) gives the opposite result.',
  'Conductivity test: water conducts electricity, so the bulb lights for the O/W emulsion but not for the W/O emulsion.',
  'The emulsifying agent decides the type: high-HLB surfactants (8–18, such as polysorbates or Tweens) and gums such as acacia give O/W; low-HLB surfactants (3–6, such as sorbitan esters or Spans) and wool fat give W/O.'],
 key='Other identification tests: fluorescence (oil fluoresces under UV) and cobalt chloride paper (turns from blue to pink with an O/W emulsion). Instability: creaming (reversible), cracking (irreversible) and phase inversion.',
 svg='''
<circle id="em-ow" cx="170" cy="170" r="120" fill="#cfe3f5" stroke="var(--mute)" stroke-width="2"/>
<g class="em-oil" fill="#f2c94c" stroke="#c9a227">''' + ''.join('<circle cx="%d" cy="%d" r="%d"/>' % (170 + dx, 170 + dy, r) for dx, dy, r in ((-50, -40, 16), (20, -60, 12), (50, -10, 18), (-20, 10, 14), (-60, 40, 12), (30, 50, 16), (0, -20, 10), (70, 40, 10))) + '''</g>
<circle id="em-wo" cx="470" cy="170" r="120" fill="#f6e3a1" stroke="var(--mute)" stroke-width="2"/>
<g class="em-wat" fill="#cfe3f5" stroke="#7aa8d6">''' + ''.join('<circle cx="%d" cy="%d" r="%d"/>' % (470 + dx, 170 + dy, r) for dx, dy, r in ((-50, -40, 16), (20, -60, 12), (50, -10, 18), (-20, 10, 14), (-60, 40, 12), (30, 50, 16), (0, -20, 10), (70, 40, 10))) + '''</g>
<text class="lbl" x="120" y="316">O/W (oil in water)</text><text class="lbl" x="420" y="316">W/O (water in oil)</text>
<g class="on1 off2"><text class="lbl" x="110" y="30" style="fill:var(--pharm)">+ water → mixes evenly</text><text class="lbl" x="410" y="30" style="fill:var(--patho)">+ water → stays separate</text>
<g fill="#cfe3f5" stroke="#7aa8d6"><ellipse cx="470" cy="60" rx="34" ry="10"/></g></g>
<g class="on2 off3"><text class="lbl" x="110" y="30">+ amaranth (red dye)</text><text class="lbl" x="410" y="30">+ amaranth (red dye)</text></g>
<g class="on3 off4"><circle class="glow" cx="170" cy="30" r="12" fill="#ffd23f" stroke="var(--ink)"/><text class="lbl" x="190" y="35" style="fill:var(--pharm)">conducts</text>
<circle cx="470" cy="30" r="12" fill="var(--soft)" stroke="var(--ink)"/><text class="lbl" x="490" y="35" style="fill:var(--patho)">no current</text></g>
<g class="on4"><text class="lbl" x="110" y="30" style="fill:var(--pharm)">HLB 8–18: Tweens, acacia</text><text class="lbl" x="410" y="30" style="fill:var(--pharm)">HLB 3–6: Spans, wool fat</text></g>
<text class="lbl m" x="10" y="350">Yellow = oil · blue = water</text>
''')

css = '''
#gd-heap,#gd-pile{transform-box:fill-box;transform-origin:center bottom}
.s1 #gd-heap{transform:scale(1.25)}.s2 #gd-heap{transform:scale(1.55)}.s3 #gd-heap{transform:scale(1.95)}.s4 #gd-heap{transform:scale(2.5)}
.s1 #gd-heap ellipse{fill:#ee6b7c}.s2 #gd-heap ellipse{fill:#f28e9b}.s3 #gd-heap ellipse{fill:#f5adb6}.s4 #gd-heap ellipse{fill:#f8c8cf}
.s1 #gd-pile{transform:scale(.97)}.s2 #gd-pile{transform:scale(.9)}.s3 #gd-pile{transform:scale(.75)}.s4 #gd-pile{transform:scale(0)}
.tb0{stroke:var(--accent)!important;fill:var(--soft)!important}
.s1 .tb0{stroke:var(--line)!important;fill:var(--card)!important}
.s1 .tb1,.s2 .tb2,.s3 .tb3,.s4 .tb4,.s5 .tb5{stroke:var(--accent)!important;fill:var(--soft)!important}
.s2 .tb1,.s3 .tb2,.s4 .tb3,.s5 .tb4{stroke:var(--line)!important;fill:var(--card)!important}
.drip{animation:drip 1.1s ease-in infinite}
@keyframes drip{from{transform:translateY(0);opacity:1}to{transform:translateY(40px);opacity:0}}
.press{animation:press 1.6s ease-in-out infinite}
@keyframes press{0%,100%{transform:translateY(0)}45%,55%{transform:translateY(56px)}}
.tabl{animation:eject 1.6s ease-in-out infinite}
@keyframes eject{0%,60%{transform:translateY(0)}85%,100%{transform:translateY(-50px)}}
#su-d,#su-f{transform-box:fill-box;transform-origin:center bottom}
.s1 #su-d{transform:scaleY(.8)}.s2 #su-d{transform:scaleY(.12)}
.s1 #su-f{transform:scaleY(.52)}.s2 #su-f{transform:scaleY(.48)}
.s3 #su-f{transform:none}
.s1 #em-ow{fill:#bcd8f0}.s2 #em-ow{fill:#f19aa6}.s3 #em-ow{fill:#cfe3f5}
.s2 .em-wat{fill:#f19aa6}.s3 .em-wat{fill:#cfe3f5}
.glow{animation:pulse .8s ease-in-out infinite alternate}
@keyframes pulse{to{opacity:.5}}
'''

# ---------------------------------------------------------------- notes
U1 = '''
<h3>History of the pharmacy profession in India</h3>
<p>India had an ancient tradition of medicine-making in Ayurveda (Charaka Samhita, Sushruta Samhita), Siddha and Unani, where the physician also prepared the medicines. Modern (allopathic) pharmacy arrived with British rule, and for a long time medicines were imported and dispensed by compounders with little formal training.</p>
<table><tr><th>Period / year</th><th>Milestone</th></tr>
<tr><td>Early 1800s</td><td>First chemist shops in British India, e.g. Bathgate &amp; Co. in Calcutta (1811)</td></tr>
<tr><td>1901</td><td>Bengal Chemical and Pharmaceutical Works founded in Calcutta by Acharya P. C. Ray, a landmark of the Indian industry</td></tr>
<tr><td>1907–1935</td><td>Early Indian firms such as Alembic (1907) and Cipla (1935)</td></tr>
<tr><td>1930–31</td><td>Drugs Enquiry Committee (Chopra Committee) reports on poor drug quality and recommends legislation, a pharmacopoeia and trained pharmacists</td></tr>
<tr><td>1932–37</td><td>Prof. M. L. Schroff begins pharmacy education at Banaras Hindu University; the B.Pharm course starts in 1937. He is called the father of pharmacy education in India</td></tr>
<tr><td>1939</td><td>Indian Pharmaceutical Association (IPA) founded</td></tr>
<tr><td>1940 / 1945</td><td>Drugs Act 1940 (now the Drugs and Cosmetics Act) and Drugs and Cosmetics Rules 1945 regulate import, manufacture and sale</td></tr>
<tr><td>1946 / 1955</td><td>Indian Pharmacopoeial List (1946); first Indian Pharmacopoeia (1955)</td></tr>
<tr><td>1948 / 1949</td><td>Pharmacy Act 1948; Pharmacy Council of India (PCI) constituted in 1949 to regulate education and registration of pharmacists</td></tr>
<tr><td>1954</td><td>Drugs and Magic Remedies (Objectionable Advertisements) Act</td></tr>
<tr><td>1961</td><td>Indian Drugs and Pharmaceuticals Ltd (IDPL), a public-sector manufacturer</td></tr>
<tr><td>1970</td><td>Patents Act allows only process patents for drugs, leading to the growth of the Indian generic industry</td></tr>
<tr><td>1990s</td><td>NIPER (Mohali) set up; NPPA (1997) regulates drug prices</td></tr>
<tr><td>2005</td><td>Product patents restored under TRIPS; Indian Pharmacopoeia Commission becomes an autonomous body</td></tr>
<tr><td>2008 onwards</td><td>Pharm.D introduced (2008); Pharmacy Practice Regulations (2015); B.Pharm moves to the NEP 2020 framework</td></tr></table>
<p>Today India is a leading supplier of generic medicines and vaccines worldwide (often called the "pharmacy of the world"). Important organisations: PCI, CDSCO (headed by the DCGI), Indian Pharmacopoeia Commission (IPC), NPPA, IPA, APTI (teachers), IHPA (hospital pharmacists) and IPGA (graduates).</p>

<h3>Scope of the pharmacy profession</h3>
<table><tr><th>Area</th><th>Roles and responsibilities</th></tr>
<tr><td>Community (retail) pharmacy</td><td>Dispensing prescriptions, checking for errors and interactions, patient counselling, OTC advice, health screening (BP, glucose), health promotion, record keeping under the Drugs and Cosmetics Act</td></tr>
<tr><td>Hospital pharmacy</td><td>Procurement, storage and inventory, formulary management, inpatient and outpatient dispensing, IV admixtures and sterile compounding, drug information, pharmacy and therapeutics committee</td></tr>
<tr><td>Clinical pharmacy</td><td>Ward rounds, medication review, therapeutic drug monitoring, adverse drug reaction monitoring (pharmacovigilance), dose individualisation, patient education</td></tr>
<tr><td>Industrial pharmacy</td><td>Research and development (formulation, analytical), production, quality control and quality assurance, regulatory affairs, packaging, marketing and sales, clinical research</td></tr>
<tr><td>Other</td><td>Academia, drug regulation (drug inspectors, analysts), public health, medical writing, pharmacoeconomics</td></tr></table>

<h3>Pharmacopoeias</h3>
<div class="def"><b>Definition</b>A pharmacopoeia is an official, legally recognised book of standards for drugs: their identity, purity, strength, quality and the methods used to test them.</div>
<table><tr><th>Book</th><th>Notes</th></tr>
<tr><td>Indian Pharmacopoeia (IP)</td><td>Published by the Indian Pharmacopoeia Commission (Ghaziabad) for the Ministry of Health; the official book of standards under the Drugs and Cosmetics Act. First edition 1955; the current edition is IP 2022</td></tr>
<tr><td>British Pharmacopoeia (BP)</td><td>First published 1864; standards for medicines in the UK and many Commonwealth countries; revised yearly</td></tr>
<tr><td>United States Pharmacopeia (USP–NF)</td><td>First published 1820; combined with the National Formulary; covers drug substances, products, excipients and dietary supplements</td></tr>
<tr><td>British Pharmaceutical Codex (BPC)</td><td>Supplement to the BP with formulae of preparations and information on drugs (first 1907); many classic formulae such as "Iodine Gargle BPC" come from it</td></tr>
<tr><td>International Pharmacopoeia (Ph. Int.)</td><td>Published by WHO as recommended standards, especially for essential medicines in developing countries</td></tr>
<tr><td>Others</td><td>European (Ph. Eur.), Japanese (JP), Chinese pharmacopoeias</td></tr>
<tr><td>National Formulary of India (NFI)</td><td>Published by IPC; guide to rational use of medicines for prescribers and pharmacists (doses, indications, interactions, counselling)</td></tr></table>
<h4>Structure and content of the Indian Pharmacopoeia</h4>
<p>Front matter (legal notices, preface, Commission members), <b>general notices</b> (rules for interpreting monographs), <b>general chapters or appendices</b> (apparatus, methods of analysis, biological tests, reagents and solutions), <b>monographs</b> (drug substances, dosage forms, excipients, vaccines and biologicals, herbal products, radiopharmaceuticals, veterinary products), and the index.</p>
<h4>Format of a model IP monograph (e.g. a drug such as paracetamol)</h4>
<ol><li>Title (official name) and synonym</li><li>Structure, molecular formula, molecular weight</li><li>Chemical name and content limits (e.g. "contains not less than 99.0% and not more than 101.0%")</li><li>Category and usual dose (in some editions)</li><li>Description and solubility</li><li>Identification tests (IR, UV, chemical tests)</li><li>Tests for purity: clarity and colour, pH, related substances, heavy metals, sulphated ash, loss on drying</li><li>Assay</li><li>Storage and labelling</li></ol>

<h3>Prescription</h3>
<div class="def"><b>Definition</b>A prescription is a written order from a registered medical practitioner (or dentist, veterinarian) to a pharmacist to prepare and dispense a medicine for a patient, with directions for use.</div>
<h4>Parts of a prescription</h4>
<ol><li><b>Date</b> (prescriptions for some drugs are valid only for a limited time).</li>
<li><b>Patient details</b>: name, age (important for dose), sex, address.</li>
<li><b>Superscription</b>: the symbol ℞ (Latin <i>recipe</i>, "take thou").</li>
<li><b>Inscription</b>: the main part; names and quantities of ingredients.</li>
<li><b>Subscription</b>: directions to the pharmacist on the dosage form and quantity to dispense.</li>
<li><b>Signatura</b> (transcription; "Sig."): directions for the patient, to go on the label.</li>
<li><b>Renewal instructions</b> (refills).</li>
<li><b>Prescriber's signature</b>, name, qualification, address and registration number.</li></ol>
<h4>Handling of a prescription</h4>
<p>Receive it and check it is genuine, complete and legal → read it carefully and check the doses, interactions and contraindications (clarify doubts with the prescriber, never guess) → number and price it → prepare or collect the medicine → label (name of patient, drug, strength, directions, date, pharmacy details, cautionary labels) → final check → pack → hand over with counselling → record and file (as required for scheduled drugs).</p>
<h4>Latin terms and abbreviations</h4>
<table><tr><th>Abbreviation</th><th>Latin</th><th>Meaning</th></tr>
<tr><td>a.c. / p.c.</td><td>ante cibum / post cibum</td><td>before food / after food</td></tr>
<tr><td>o.d.</td><td>omni die</td><td>once daily</td></tr>
<tr><td>b.d. / b.i.d.</td><td>bis in die</td><td>twice a day</td></tr>
<tr><td>t.d.s. / t.i.d.</td><td>ter die sumendum / ter in die</td><td>three times a day</td></tr>
<tr><td>q.i.d. / q.d.s.</td><td>quater in die</td><td>four times a day</td></tr>
<tr><td>h.s.</td><td>hora somni</td><td>at bedtime</td></tr>
<tr><td>stat</td><td>statim</td><td>immediately</td></tr>
<tr><td>s.o.s. / p.r.n.</td><td>si opus sit / pro re nata</td><td>if necessary / when required</td></tr>
<tr><td>q.s.</td><td>quantum sufficiat</td><td>a sufficient quantity</td></tr>
<tr><td>ad</td><td>ad</td><td>up to (make up to a volume)</td></tr>
<tr><td>aa</td><td>ana</td><td>of each</td></tr>
<tr><td>Mist. / Ung. / Gtt.</td><td>mistura / unguentum / guttae</td><td>mixture / ointment / drops</td></tr>
<tr><td>p.o.</td><td>per os</td><td>by mouth</td></tr>
<tr><td>i.v. / i.m. / s.c.</td><td>—</td><td>intravenous / intramuscular / subcutaneous</td></tr></table>
'''

U2 = '''
<h3>Metric system of weights and measures</h3>
<p>The metric (SI) system is decimal: units differ by powers of ten.</p>
<table><tr><th>Quantity</th><th>Units</th></tr>
<tr><td>Mass</td><td>1 kg = 1000 g; 1 g = 1000 mg; 1 mg = 1000 µg (mcg); 1 µg = 1000 ng</td></tr>
<tr><td>Volume</td><td>1 L = 1000 mL; 1 mL = 1000 µL; 1 mL ≈ 1 cm³</td></tr>
<tr><td>Length</td><td>1 m = 100 cm = 1000 mm</td></tr></table>
<p>Prefixes: kilo (10³), deci (10⁻¹), centi (10⁻²), milli (10⁻³), micro (10⁻⁶), nano (10⁻⁹). Write "microgram" in full on labels to avoid confusing µg with mg. Old units you may still meet: 1 grain = 64.8 mg; 1 teaspoonful = 5 mL; 1 tablespoonful = 15 mL.</p>
<p><b>Scientific notation</b> writes numbers as a × 10ⁿ (1 ≤ a &lt; 10): 0.00052 g = 5.2 × 10⁻⁴ g; 3,700,000,000 = 3.7 × 10⁹.</p>

<h3>Alligation</h3>
<p><b>Alligation medial</b> finds the strength of a mixture of known quantities: % of mixture = Σ(quantity × %) / total quantity.</p>
<p><b>Alligation alternate</b> finds the proportions of a higher and a lower strength needed to make an intermediate strength. Write the strengths in a grid; the parts of each are the differences taken diagonally.</p>
<p><b>Example:</b> how much 95% and 50% alcohol are needed to make 70% alcohol?</p>
<ul><li>Parts of 95% = 70 − 50 = 20</li><li>Parts of 50% = 95 − 70 = 25</li></ul>
<p>So mix 20 parts of 95% with 25 parts of 50%. For 900 mL: 95% = 900 × 20/45 = 400 mL; 50% = 500 mL. (Check: 400 × 0.95 + 500 × 0.50 = 630 mL = 70% of 900.) Volumes of alcohol and water contract on mixing, so in practice the final volume is adjusted.</p>

<h3>Proof spirit</h3>
<p><b>Proof spirit</b> is a mixture of ethanol and water containing about 57.1% v/v ethanol (in the UK system: the strength at which spirit poured on gunpowder still let it ignite). A spirit stronger than this is <b>over proof (OP)</b>, weaker is <b>under proof (UP)</b>.</p>
<p class="eq">Proof strength = % v/v × 100 / 57.1 (≈ % v/v × 1.75)</p>
<ul><li>90% v/v alcohol: 90 × 1.75 = 157.5 proof, i.e. 57.5° OP.</li>
<li>40% v/v alcohol: 40 × 1.75 = 70 proof, i.e. 30° UP.</li></ul>
<p>The US system is simpler: proof = 2 × % v/v (so 40% v/v = 80 US proof). Proof strength matters for excise duty on alcohol.</p>

<h3>Isotonic solutions</h3>
<p>Isotonic solutions have the same osmotic pressure as blood and tears (equal to 0.9% w/v NaCl; freezing point −0.52 °C). Adjust with the freezing point method, W = (0.52 − a) / b, where b = 0.576 for NaCl, or the sodium chloride equivalent method. Worked examples are in the <a href="../bp106t/index.html#unit-2">BP106T notes, Unit II</a>.</p>

<h3>Dilute solutions: percentage and ratio strength</h3>
<ul><li><b>% w/v</b>: g of solute in 100 mL of solution; <b>% w/w</b>: g in 100 g; <b>% v/v</b>: mL in 100 mL.</li>
<li><b>Ratio strength</b>: 1 in 1000 (1:1000) means 1 g in 1000 mL = 0.1% w/v. To convert, % = 100 / ratio.</li></ul>
<p class="eq">C₁V₁ = C₂V₂ (concentration × volume of stock = concentration × volume of dilution)</p>
<p><b>Example:</b> make 500 mL of 1:5000 potassium permanganate from a 1% w/v stock. 1:5000 = 0.02%. V₁ = (0.02 × 500) / 1 = <b>10 mL</b> of stock, made up to 500 mL with water.</p>

<h3>Geometric dilution</h3>
{{plate:geometric-dilution}}

<h3>Posology</h3>
<div class="def"><b>Definition</b>Posology (Greek <i>posos</i>, how much; <i>logos</i>, study) is the study of doses of medicines.</div>
<p><b>Factors affecting dose:</b> age, body weight, body surface area, sex, pregnancy and lactation, route of administration, time of administration, disease state (kidney and liver function), tolerance, idiosyncrasy, genetic factors, drug interactions, and environment.</p>
<h4>Dose calculations for children</h4>
<table><tr><th>Rule</th><th>Formula (child dose =)</th><th>Used for</th></tr>
<tr><td>Young's</td><td>Age (years) / (age + 12) × adult dose</td><td>Children 1–12 years</td></tr>
<tr><td>Cowling's</td><td>Age at next birthday / 24 × adult dose</td><td>Children</td></tr>
<tr><td>Dilling's</td><td>Age (years) / 20 × adult dose</td><td>Children 4–20 years</td></tr>
<tr><td>Fried's</td><td>Age (months) / 150 × adult dose</td><td>Infants under 1 year</td></tr>
<tr><td>Clark's (weight)</td><td>Weight (lb) / 150 × adult dose, or weight (kg) / 70 × adult dose</td><td>Any age</td></tr>
<tr><td>Body surface area</td><td>BSA (m²) / 1.73 × adult dose</td><td>Most accurate; anticancer drugs</td></tr></table>
<p><b>Worked examples</b> (adult dose 500 mg):</p>
<ul><li>Young's, 6-year-old: 6 / (6 + 12) × 500 = <b>166.7 mg</b></li>
<li>Clark's, 20 kg child: 20 / 70 × 500 = <b>142.9 mg</b></li>
<li>Fried's, 9-month-old: 9 / 150 × 500 = <b>30 mg</b></li>
<li>BSA 0.8 m²: 0.8 / 1.73 × 500 = <b>231 mg</b></li></ul>
<p>Many drugs today are dosed per kg (mg/kg). Age rules are approximate; always check a paediatric reference.</p>

<h3>Introduction to dosage forms</h3>
<p>A <b>dosage form</b> is the physical form in which a drug is given (tablet, syrup, injection), made from the drug plus excipients.</p>
<table><tr><th>Basis</th><th>Classes</th></tr>
<tr><td>Physical state</td><td>Solid (powders, granules, tablets, capsules, pills, lozenges); semisolid (ointments, creams, pastes, gels, suppositories); liquid (solutions, syrups, elixirs, suspensions, emulsions, injections); gaseous (inhalations, aerosols)</td></tr>
<tr><td>Route</td><td>Oral, sublingual and buccal, parenteral (IV, IM, SC, intradermal), topical, rectal, vaginal, inhalation, nasal, ophthalmic, otic, transdermal</td></tr></table>
<table><tr><th>Route</th><th>Advantages</th><th>Disadvantages</th></tr>
<tr><td>Oral</td><td>Safe, convenient, cheap, self-administered</td><td>Slow; first-pass metabolism; not for vomiting or unconscious patients; drugs destroyed by acid or enzymes</td></tr>
<tr><td>Sublingual</td><td>Rapid; avoids first-pass (glyceryl trinitrate)</td><td>Only small doses of suitable drugs</td></tr>
<tr><td>Intravenous</td><td>Immediate, 100% bioavailability, precise control</td><td>Needs sterility and skill; risk of infection, thrombophlebitis, overdose cannot be recalled</td></tr>
<tr><td>Intramuscular / subcutaneous</td><td>Fairly rapid; depot preparations possible</td><td>Painful; limited volume</td></tr>
<tr><td>Rectal</td><td>For vomiting or unconscious patients and children; partly avoids first-pass</td><td>Erratic absorption, less acceptable</td></tr>
<tr><td>Inhalation</td><td>Rapid local action in lungs, small dose (salbutamol)</td><td>Needs technique and devices</td></tr>
<tr><td>Topical / transdermal</td><td>Local action; steady levels over days (patches)</td><td>Limited to potent, skin-permeable drugs; irritation</td></tr></table>

<h3>Active pharmaceutical ingredients and excipients</h3>
<p><b>API</b> (active pharmaceutical ingredient, drug substance): the substance that produces the therapeutic effect. <b>Excipients</b>: all other ingredients, which help make, preserve and deliver the dose.</p>
<p><b>Ideal characteristics of an excipient:</b> pharmacologically inert and non-toxic; physically and chemically stable; compatible with the drug and packaging; does not reduce bioavailability; acceptable taste, colour and odour; meets pharmacopoeial standards; inexpensive and readily available.</p>
<p><b>Importance:</b> give bulk to small doses, help processing (flow, compression), control release, improve stability (preservatives, antioxidants, buffers), improve patient acceptance (taste, colour), and help identification.</p>
<table><tr><th>Excipient</th><th>Examples</th></tr>
<tr><td>Diluents (fillers)</td><td>Lactose, microcrystalline cellulose, starch, dicalcium phosphate, mannitol</td></tr>
<tr><td>Binders</td><td>Starch paste, PVP (povidone), acacia, gelatin, HPMC</td></tr>
<tr><td>Disintegrants</td><td>Starch, croscarmellose sodium, crospovidone, sodium starch glycolate</td></tr>
<tr><td>Lubricants and glidants</td><td>Magnesium stearate, stearic acid; colloidal silica, talc</td></tr>
<tr><td>Preservatives</td><td>Methyl and propyl paraben, benzalkonium chloride, sodium benzoate</td></tr>
<tr><td>Antioxidants</td><td>Ascorbic acid, sodium metabisulphite, BHA, BHT</td></tr>
<tr><td>Sweeteners, flavours, colours</td><td>Sucrose, sorbitol, saccharin, sucralose; peppermint; approved dyes</td></tr>
<tr><td>Suspending and emulsifying agents</td><td>Tragacanth, methylcellulose, xanthan gum; acacia, polysorbates, sorbitan esters</td></tr></table>
'''

U3 = '''
<h3>Powders</h3>
<p>Powders are finely divided dry drugs or chemicals for internal or external use.</p>
<table><tr><th>Class</th><th>Examples</th></tr>
<tr><td>Bulk powders for internal use</td><td>Non-potent drugs measured by the patient (antacid powders, laxatives)</td></tr>
<tr><td>Bulk powders for external use</td><td>Dusting powders, insufflations (blown into body cavities), snuffs, dentifrices</td></tr>
<tr><td>Divided powders</td><td>Individual doses wrapped in papers or sachets (cachets for unpleasant drugs)</td></tr>
<tr><td>Special types</td><td>Effervescent powders and granules</td></tr></table>
<p><b>Advantages:</b> flexible dosing, more stable than liquids, quick dissolution and absorption, easy for large doses, convenient for children who cannot swallow tablets. <b>Disadvantages:</b> unpleasant taste not masked, unsuitable for drugs harmed by moisture or air, inaccurate dosing with bulk powders, time-consuming to prepare, inconvenient to carry.</p>
<h4>Special powders</h4>
<ul><li><b>Dusting powders:</b> very fine, free-flowing, for local application to intact skin (antiseptic, antifungal, astringent, lubricant). Bases: talc, starch, zinc oxide, kaolin. Powders for wounds or broken skin must be sterile (talc can carry tetanus spores). Dispensed in sifter-top containers labelled "For external use only".</li>
<li><b>Effervescent powders and granules:</b> contain sodium bicarbonate with citric and/or tartaric acid; in water they release CO₂, which masks taste and helps dissolution. Prepared by the fusion (dry) method, using the water of crystallisation of citric acid, or by the wet method with alcohol. Stored in airtight containers.</li>
<li><b>Efflorescent powders:</b> crystalline salts that lose water of crystallisation on standing or trituration and turn damp or sticky (alum, citric acid, caffeine, sodium carbonate, ferrous sulphate). Use the anhydrous or dried form, or wrap in waxed or double paper.</li>
<li><b>Hygroscopic and deliquescent powders:</b> absorb moisture from air, and deliquescent ones dissolve in it (ammonium chloride, potassium citrate, calcium chloride, sodium iodide). Dispense in airtight containers or waxed or double wrapping; avoid trituration in humid air.</li>
<li><b>Eutectic mixtures:</b> substances that liquefy when mixed because the mixture melts below room temperature (camphor, menthol, thymol, phenol, chloral hydrate, aspirin with phenazone). Methods: mix each separately with an inert adsorbent (light magnesium oxide, kaolin) and combine lightly; or allow them to liquefy and absorb the liquid onto the adsorbent; or dispense separately.</li></ul>
<p><b>Methods of preparation:</b> size reduction (trituration in a mortar, levigation with a liquid, pulverisation by intervention with a volatile solvent), mixing (spatulation, trituration, geometric dilution, sifting, tumbling), then weighing and packing (folding papers, sachets, jars).</p>

<h3>Tablets</h3>
<div class="def"><b>Definition</b>Tablets are solid unit dosage forms containing one or more drugs, with or without excipients, made by compression (compressed tablets) or by moulding (moulded tablets).</div>
<table><tr><th>Type</th><th>Description / example</th></tr>
<tr><td>Compressed tablets</td><td>Standard tablets made by compression</td></tr>
<tr><td>Multiple compressed</td><td>Layered or compression-coated tablets to separate incompatible drugs</td></tr>
<tr><td>Sugar-coated</td><td>Mask taste and odour, improve appearance (vitamin tablets)</td></tr>
<tr><td>Film-coated</td><td>Thin polymer coat (HPMC); quicker than sugar coating</td></tr>
<tr><td>Enteric-coated</td><td>Resist stomach acid and dissolve in the intestine (enteric aspirin, pantoprazole)</td></tr>
<tr><td>Chewable</td><td>Chewed before swallowing (antacids, albendazole)</td></tr>
<tr><td>Effervescent</td><td>Dissolve in water with CO₂ release (soluble aspirin)</td></tr>
<tr><td>Buccal and sublingual</td><td>Dissolve in the cheek pouch or under the tongue (glyceryl trinitrate)</td></tr>
<tr><td>Dispersible / orally disintegrating</td><td>Disperse in water or on the tongue (ondansetron ODT)</td></tr>
<tr><td>Sustained / controlled release</td><td>Release drug slowly over a long time (nifedipine SR)</td></tr>
<tr><td>Lozenges and troches</td><td>Dissolve slowly in the mouth for local action</td></tr>
<tr><td>Moulded tablets (tablet triturates)</td><td>Small, soft, quick-dissolving tablets made by forcing moistened powder into moulds and drying</td></tr>
<tr><td>Pills</td><td>Small spherical oral doses made from a plastic pill mass (drug + excipient), rolled and cut; largely historical</td></tr></table>
<p><b>Advantages:</b> accurate dose, stable, compact, easy to carry, tasteless (coating), cheapest to make in bulk, tamper-resistant, can control release. <b>Disadvantages:</b> hard to swallow for children and the elderly, slower onset than liquids, some drugs do not compress, bioavailability can vary.</p>
{{plate:wet-granulation}}

<h3>Capsules</h3>
<div class="def"><b>Definition</b>Capsules are solid dosage forms in which the drug is enclosed in a hard or soft soluble shell, usually of gelatin.</div>
<ul><li><b>Hard gelatin capsules:</b> two pieces (body and cap) filled with powders, granules or pellets. Shell: gelatin, water, colourants, opacifier (titanium dioxide), preservatives. HPMC capsules are a vegetarian alternative.</li>
<li><b>Soft gelatin capsules (softgels):</b> one-piece, hermetically sealed, filled with liquids, oils or pastes (vitamin E, cod liver oil). Shell has a plasticiser (glycerin, sorbitol). Made by the plate process or the rotary die process.</li></ul>
<table><tr><th>Size</th><th>000</th><th>00</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr>
<tr><td>Volume (mL, approx.)</td><td>1.37</td><td>0.95</td><td>0.68</td><td>0.50</td><td>0.37</td><td>0.30</td><td>0.21</td><td>0.13</td></tr></table>
<p>Size 000 is the largest and 5 the smallest; 0 to 4 are most used for humans.</p>
<p><b>Advantages:</b> tasteless and odourless, easy to swallow, quick release, flexible formulation, liquids can be made solid-dose. <b>Disadvantages:</b> unsuitable for very soluble salts (irritation) and efflorescent or deliquescent materials (soften or brittle the shell), gelatin is animal-derived, sensitive to humidity.</p>
<p><b>Fill excipients:</b> diluents (lactose, starch), lubricants and glidants (magnesium stearate, talc, silica), wetting agents (sodium lauryl sulphate), disintegrants. <b>Filling:</b> hand filling (punch method), hand-operated filling boards, semi-automatic and automatic machines.</p>
'''

U4 = '''
<h3>Monophasic liquids for internal use</h3>
<table><tr><th>Preparation</th><th>Definition and preparation</th><th>Example</th></tr>
<tr><td>Aromatic waters</td><td>Clear, saturated aqueous solutions of volatile oils or other volatile substances; used as flavoured vehicles. Made by distillation, by the solution method (oil shaken with talc and water, then filtered) or by diluting a concentrated water</td><td>Peppermint water, chloroform water</td></tr>
<tr><td>Syrups</td><td>Concentrated aqueous solutions of sugar (simple syrup IP is about 66.7% w/w sucrose); the high sugar content resists microbial growth. Made by heat, agitation without heat, or percolation; medicated syrups contain drugs</td><td>Simple syrup, paracetamol syrup</td></tr>
<tr><td>Elixirs</td><td>Clear, sweetened, flavoured hydro-alcoholic solutions for oral use; alcohol keeps both water- and alcohol-soluble ingredients in solution</td><td>Paediatric elixirs, phenobarbital elixir</td></tr>
<tr><td>Linctuses</td><td>Viscous liquids for cough, sipped slowly without water so they coat the throat; usually with syrup</td><td>Simple linctus, codeine linctus</td></tr></table>

<h3>Liquids for external use and body cavities</h3>
<table><tr><th>Preparation</th><th>Key points</th><th>Example</th></tr>
<tr><td>Liniments</td><td>Liquids (alcoholic or oily) rubbed onto the skin; counter-irritant or analgesic; not for broken skin</td><td>Turpentine liniment, methyl salicylate liniment</td></tr>
<tr><td>Lotions</td><td>Applied to the skin without rubbing; cooling, soothing or protective</td><td>Calamine lotion</td></tr>
<tr><td>Throat paints</td><td>Viscous liquids (glycerin base) painted onto the throat; glycerin makes them stick</td><td>Compound iodine paint (Mandl's paint)</td></tr>
<tr><td>Applications</td><td>Liquids or semi-liquids applied to the skin, often for scalp conditions or parasites</td><td>Benzyl benzoate application</td></tr>
<tr><td>Gargles</td><td>Aqueous solutions, usually concentrated and diluted before use, for the throat; not swallowed</td><td>Povidone-iodine gargle, iodine gargle BPC</td></tr>
<tr><td>Mouthwashes</td><td>Aqueous solutions to cleanse and deodorise the mouth</td><td>Compound sodium chloride mouthwash, chlorhexidine mouthwash</td></tr>
<tr><td>Enemas</td><td>Rectal liquids. Evacuant enemas (soap, sodium phosphate) empty the bowel; retention enemas (corticosteroids) act locally or systemically. Warmed to body temperature</td><td>Sodium phosphate enema</td></tr>
<tr><td>Eye drops</td><td>Sterile, ideally isotonic and buffered solutions or suspensions; preserved (benzalkonium chloride) in multi-dose containers; discard 4 weeks after opening</td><td>Chloramphenicol eye drops</td></tr>
<tr><td>Ear drops</td><td>Vehicles are water, glycerin, propylene glycol or alcohol; for wax softening, infection or pain</td><td>Sodium bicarbonate ear drops</td></tr>
<tr><td>Nasal drops</td><td>Aqueous, isotonic, near-neutral pH; oily vehicles avoided (risk of lipid pneumonia)</td><td>Saline nasal drops, xylometazoline drops</td></tr>
<tr><td>Tinctures</td><td>Alcoholic or hydro-alcoholic solutions of plant drugs or chemicals, made by maceration, percolation or solution</td><td>Tincture of iodine, tincture of benzoin compound</td></tr></table>
<p><b>Official preparations</b> are made exactly to the formula in a pharmacopoeia or formulary. Their excipients include vehicles (purified water, alcohol, glycerin), co-solvents, sweeteners, flavours, colours, preservatives, buffers, antioxidants and viscosity modifiers. General methods: simple solution, maceration, percolation and distillation.</p>

<h3>Suspensions</h3>
<div class="def"><b>Definition</b>A suspension is a biphasic liquid dosage form in which finely divided insoluble solid particles (dispersed phase) are dispersed in a liquid (continuous phase).</div>
<p>Used for insoluble drugs, to mask bitter taste (insoluble forms taste less), for sustained release and for drugs unstable in solution. <b>Disadvantages:</b> physical instability (settling, caking), must be shaken, bulky.</p>
<table><tr><th>Feature</th><th>Flocculated</th><th>Deflocculated</th></tr>
<tr><td>Particles</td><td>Form loose aggregates (flocs)</td><td>Remain separate</td></tr>
<tr><td>Rate of settling</td><td>Fast</td><td>Slow</td></tr>
<tr><td>Supernatant</td><td>Clear quickly</td><td>Stays cloudy</td></tr>
<tr><td>Sediment</td><td>Loose, bulky, easily redispersed</td><td>Compact; forms a hard cake</td></tr>
<tr><td>Appearance</td><td>Less elegant</td><td>More elegant, uniform</td></tr></table>
{{plate:suspension}}
<p><b>Formulation excipients:</b> suspending agents (acacia, tragacanth, methylcellulose, sodium CMC, bentonite, xanthan gum), wetting agents for hydrophobic powders (polysorbates, glycerin, alcohol), flocculating agents (electrolytes, surfactants, polymers), buffers, preservatives, sweeteners, flavours and colours.</p>
<p><b>General methods of preparation:</b> (1) dispersion: triturate the insoluble powder with a little vehicle containing wetting and suspending agents to a smooth paste, then add the rest of the vehicle gradually; (2) precipitation: produce the insoluble drug in the vehicle by changing solvent, pH or by a chemical reaction. Label "Shake well before use".</p>

<h3>Emulsions</h3>
<div class="def"><b>Definition</b>An emulsion is a biphasic system of two immiscible liquids, one dispersed as fine droplets in the other, stabilised by an emulsifying agent.</div>
<p><b>Types:</b> oil-in-water (O/W), water-in-oil (W/O), multiple emulsions (W/O/W, O/W/O), and microemulsions (transparent, droplets below about 100 nm).</p>
<p><b>Emulsifying agents:</b> natural (acacia, tragacanth, gelatin, egg yolk and lecithin, wool fat), synthetic surfactants (anionic: sodium lauryl sulphate; cationic: cetrimide; non-ionic: polysorbates or Tweens for O/W, sorbitan esters or Spans for W/O) and finely divided solids (bentonite, magnesium hydroxide). HLB (hydrophilic–lipophilic balance): 3–6 favours W/O, 8–18 favours O/W.</p>
{{plate:emulsion}}
<p><b>Methods of preparation:</b></p>
<ul><li><b>Dry gum (Continental) method:</b> triturate oil with acacia, then add water all at once to form the primary emulsion. Ratio of oil : water : gum is 4 : 2 : 1 for fixed oils, 3 : 2 : 1 for mineral oil, 2 : 2 : 1 for volatile oils.</li>
<li><b>Wet gum (English) method:</b> make a mucilage of gum and water first, then add the oil slowly with trituration.</li>
<li><b>Bottle (Forbes) method:</b> for volatile oils; shake oil and gum in a dry bottle, add water and shake vigorously.</li>
<li><b>In situ soap method:</b> a soap forms at the interface by reaction, e.g. oleic acid with lime water gives calcium oleate (W/O, as in oily calamine lotion).</li>
<li>Mechanical: homogenisers and colloid mills.</li></ul>
<p><b>Instability:</b> creaming (droplets rise or settle; reversible by shaking), cracking (droplets coalesce and phases separate; irreversible) and phase inversion (O/W changes to W/O).</p>
'''

U5 = '''
<h3>Semisolid dosage forms</h3>
<table><tr><th>Form</th><th>Definition</th></tr>
<tr><td>Ointments</td><td>Soft, greasy semisolids for the skin or mucous membranes; usually anhydrous, with drug dissolved or dispersed in a base</td></tr>
<tr><td>Creams</td><td>Semisolid emulsions (O/W "vanishing" creams or W/O cold creams); less greasy, easier to spread and wash off</td></tr>
<tr><td>Pastes</td><td>Stiff preparations with a high proportion of finely powdered solids (often 20–50%) in a base; protective and absorbent, stay where applied (zinc oxide paste)</td></tr>
<tr><td>Gels (jellies)</td><td>Semisolid systems of a liquid held in a three-dimensional network of a gelling agent; often clear and non-greasy (diclofenac gel)</td></tr></table>
<p><b>Classification by penetration:</b> epidermic (act on the surface), endodermic (penetrate the skin layers), diadermic (designed for systemic absorption). <b>Advantages:</b> local action with fewer systemic effects, avoid first-pass metabolism, easy to apply, protective. <b>Disadvantages:</b> greasy and staining, dose less accurate, possible irritation or allergy, physical instability.</p>
<h4>Ointment bases</h4>
<table><tr><th>Base</th><th>Examples</th><th>Properties</th></tr>
<tr><td>Oleaginous (hydrocarbon)</td><td>Soft paraffin (petrolatum), hard paraffin, liquid paraffin, vegetable oils</td><td>Occlusive, emollient, greasy, not water-washable, absorb little water</td></tr>
<tr><td>Absorption bases</td><td>Wool fat (lanolin), wool alcohols, hydrophilic petrolatum</td><td>Absorb water to form W/O emulsions; emollient</td></tr>
<tr><td>Emulsion bases: W/O</td><td>Cold cream, oily cream</td><td>Emollient, cooling as water evaporates</td></tr>
<tr><td>Emulsion bases: O/W</td><td>Hydrophilic ointment, aqueous cream, vanishing cream</td><td>Water-washable, non-greasy, can absorb exudates</td></tr>
<tr><td>Water-soluble</td><td>Polyethylene glycols (macrogols)</td><td>Non-greasy, washable, dissolve in water</td></tr></table>
<p><b>Other excipients:</b> preservatives (parabens), antioxidants, humectants (glycerin, propylene glycol), emulsifiers, penetration enhancers, and gelling agents for gels (carbomer, HPMC, sodium CMC).</p>
<p><b>General methods of preparation:</b></p>
<ul><li><b>Trituration (incorporation):</b> insoluble solids are finely powdered, levigated with a little base or liquid paraffin on a slab with a spatula, then mixed with the rest of the base.</li>
<li><b>Fusion:</b> bases are melted in order of melting point (highest first), drug added, stirred until cool and set.</li>
<li><b>Emulsification:</b> for creams, oil phase and water phase are heated separately to about 70 °C, combined with stirring, and cooled.</li>
<li><b>Gels:</b> the gelling agent is dispersed in water and allowed to hydrate; carbomer gels are thickened by neutralising with a base such as triethanolamine.</li></ul>

<h3>Suppositories and pessaries</h3>
<div class="def"><b>Definition</b>Suppositories are solid dosage forms of various shapes and weights for insertion into body cavities (most often the rectum), where they melt, soften or dissolve to release the drug. Vaginal suppositories are called pessaries.</div>
<p><b>Types:</b> rectal suppositories (about 2 g for adults, about 1 g for children; torpedo shaped), vaginal pessaries (larger, about 3–8 g; ovoid), urethral suppositories (bougies), nasal and ear suppositories (ear cones). Also vaginal tablets and capsules.</p>
<p><b>Advantages:</b> useful when oral use is impossible (vomiting, unconscious patients, infants), partly avoids first-pass metabolism, avoids gastric irritation, local action (haemorrhoids, constipation, vaginal infection). <b>Disadvantages:</b> less acceptable, erratic absorption, may leak or melt in hot climates, need special storage.</p>
<p><b>Properties of an ideal suppository base:</b> melts at body temperature (or dissolves in body fluids), non-toxic and non-irritant, compatible with drugs, stable on storage, releases the drug readily, contracts on cooling so it leaves the mould easily, has a small gap between melting and solidifying, not affected by polymorphism, and is easy to mould.</p>
<table><tr><th>Base type</th><th>Examples</th><th>Notes</th></tr>
<tr><td>Fatty (oleaginous)</td><td>Theobroma oil (cocoa butter); synthetic hard fats (Witepsol, hydrogenated vegetable oils)</td><td>Theobroma oil melts at about 30–35 °C. It is polymorphic: overheating forms unstable low-melting crystals, so melt gently below about 35 °C. Hard fats avoid this problem</td></tr>
<tr><td>Water-soluble / miscible</td><td>Glycerol–gelatin (glycero-gelatin), polyethylene glycols (macrogols)</td><td>Dissolve in body fluids rather than melt; glycero-gelatin is used for pessaries; PEG may irritate (draws water)</td></tr>
<tr><td>Emulsifying bases</td><td>Bases containing surfactants</td><td>Help disperse the drug</td></tr></table>
<p><b>Other excipients:</b> preservatives, antioxidants, emulsifiers, hardening agents and viscosity modifiers.</p>
<h4>Displacement value</h4>
<p>Because drugs differ in density from the base, a given weight of drug does not replace the same weight of base in the mould. The <b>displacement value</b> (DV) is the number of parts by weight of drug that displaces one part by weight of the base (usually theobroma oil).</p>
<p class="eq">Base required = (N × weight of base the mould holds) − (total weight of drug / DV)</p>
<p><b>Example:</b> make 10 suppositories, each containing 200 mg of bismuth subgallate (DV 2.7), in a 1 g mould. Drug = 2 g. Base = (10 × 1) − (2 / 2.7) = 10 − 0.74 = <b>9.26 g</b>. In practice, calculate for one or two extra to allow for losses.</p>
<p><b>General methods of preparation:</b> hand rolling (old), compression moulding (cold base forced into moulds; for heat-sensitive drugs) and <b>fusion or pour moulding</b> (most common): calibrate the mould, melt the base gently, disperse the drug, pour into a lubricated mould (liquid paraffin for glycero-gelatin; theobroma oil usually needs none), overfill slightly, cool, trim and remove. Store in a cool place and label "For rectal use only".</p>
'''

notes_page('bp102t', 'BP102T', 'General Pharmacy',
 'Exam-ready notes for all five units, with animations for geometric dilution, tablet making by wet granulation, suspension settling and emulsion identification tests.',
 [('Introduction to the profession of pharmacy', '9 hours', U1),
  ('Pharmaceutical calculations, posology and introduction to dosage forms', '9 hours', U2),
  ('Solid dosage forms: powders, tablets and capsules', '9 hours', U3),
  ('Monophasic and biphasic liquids', '9 hours', U4),
  ('Semisolid dosage forms and suppositories', '9 hours', U5)],
 [geo, tablet, susp, emul], css, accent='var(--pharm)', quiz=Q102, exam=E102)
