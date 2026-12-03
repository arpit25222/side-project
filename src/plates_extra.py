# Extra animation plates: extraction methods (BP105T) and limit tests (BP106T).
from gen import cylinders, drops

G = '#3a8a3a'

# ------------------------------------------------------------ extraction
soxhlet = dict(id='soxhlet', short='Soxhlet extraction',
 title='Soxhlet extraction (continuous hot extraction)',
 sub='The same small volume of solvent extracts the drug again and again.',
 steps=[
  'The coarsely powdered drug is packed in a porous thimble inside the extraction chamber. The solvent (ethanol, hexane, chloroform) is in the round-bottom flask below.',
  'The flask is heated. Solvent vapour rises through the side tube into the condenser.',
  'Vapour condenses and drips onto the drug. The chamber slowly fills with hot, fresh solvent, which dissolves the constituents.',
  'When the liquid reaches the top of the siphon tube, the whole chamber empties back into the flask in one go (siphoning), carrying the dissolved extract with it.',
  'The cycle repeats many times. Only pure solvent evaporates, so the drug is always washed with fresh solvent while the extract builds up in the flask. Efficient and economical, but unsuitable for heat-sensitive (thermolabile) constituents.'],
 key='Soxhlet = continuous hot percolation. Advantages: less solvent, exhaustive extraction, no filtration step. Limitation: prolonged heating can destroy thermolabile compounds.',
 svg='''
<rect x="176" y="20" width="48" height="96" rx="8" fill="#d9eefb" stroke="var(--mute)" stroke-width="2"/>
<path d="M186 30 q14 8 0 16 q-14 8 0 16 q14 8 0 16 q-14 8 0 16" fill="none" stroke="#5a8fd6" stroke-width="3"/>
<text class="lbl" x="236" y="40">condenser</text><text class="lbl m" x="236" y="58">(cold water)</text>
<rect x="166" y="120" width="68" height="128" rx="6" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect id="sx-ch" x="170" y="132" width="60" height="112" fill="#e7c76a" opacity=".75"/>
<rect x="180" y="150" width="40" height="86" rx="6" fill="#efe6d2" stroke="#b9a37a" stroke-width="2"/>
<g fill="#7a5a2a">''' + ''.join('<circle cx="%d" cy="%d" r="3"/>' % (186 + (k % 4) * 9, 160 + (k // 4) * 12) for k in range(28)) + '''</g>
<text class="lbl" x="34" y="190">thimble with drug</text>
<path d="M234 236 h16 v-92 h10 v120 h-10" fill="none" stroke="var(--mute)" stroke-width="4"/>
<text class="lbl" x="268" y="190">siphon tube</text>
<path d="M166 248 h-22 v-196 h32" fill="none" stroke="var(--mute)" stroke-width="5"/>
<text class="lbl" x="40" y="96">vapour tube</text>
<circle cx="200" cy="300" r="44" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path id="sx-fl" d="M160 312 a44 44 0 0 0 80 0 z" fill="#f2e3a6"/>
<rect x="190" y="248" width="20" height="16" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<text class="lbl" x="252" y="320">solvent + extract</text>
<g class="on1"><g fill="#f08a24"><path class="flick" d="M176 352 q6 -18 12 0 z"/><path class="flick u2" d="M194 352 q6 -22 12 0 z"/><path class="flick" d="M212 352 q6 -18 12 0 z"/></g>
<g fill="#3f8fe0" stroke="#fff" stroke-width="1.5"><circle class="vap" cx="144" cy="230" r="6"/><circle class="vap u2" cx="144" cy="230" r="6"/><circle class="vap u3" cx="144" cy="230" r="6"/></g></g>
<g class="on2 off4" fill="#5a8fd6"><circle class="drop" cx="200" cy="122" r="3.5"/><circle class="drop u2" cx="200" cy="122" r="3.5"/></g>
<text class="lbl on3 off4" x="268" y="140" style="fill:var(--inorg)">full → siphons back</text>
<text class="lbl on4" x="268" y="140" style="fill:#c46a10">cycle repeats</text>
''')

percolation = dict(id='percolation', short='Percolation',
 title='Maceration and percolation',
 sub='Classic cold extraction methods for tinctures and extracts.',
 steps=[
  'Maceration (simple): the drug is soaked in the solvent (menstruum) in a closed vessel for several days with frequent shaking, then strained and the marc pressed. Good for unorganised drugs and soft tissues. Percolation goes further:',
  'Imbibition: the powdered drug is moistened with menstruum and left for about 4 hours so it swells before packing; dry powder would swell inside the percolator and block it.',
  'Packing: the moist drug is packed evenly in the percolator and covered with filter paper. More menstruum is added until it covers the drug, and it stands with the outlet closed for about 24 hours (maceration stage).',
  'Percolation: the outlet is opened so the liquid drips slowly, while fresh menstruum is added on top. Fresh solvent keeps flowing over the drug, so extraction is more complete than simple maceration.',
  'The percolate is collected, the marc is pressed, the liquids are combined and adjusted to the final volume or strength. Used for potent tinctures and liquid extracts.'],
 key='Percolation steps: size reduction → imbibition (about 4 h) → packing → maceration in the percolator (about 24 h) → percolation → pressing and adjusting. Menstruum = solvent; marc = exhausted drug residue.',
 svg='''
<g class="off1"><rect x="60" y="120" width="140" height="170" rx="10" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="64" y="150" width="132" height="136" fill="#e7c76a" opacity=".7"/>
<g fill="#7a5a2a">''' + ''.join('<circle cx="%d" cy="%d" r="4"/>' % (80 + (k % 6) * 20, 240 + (k // 6) * 12) for k in range(18)) + '''</g>
<rect x="56" y="108" width="148" height="14" rx="4" fill="var(--mute)"/><text class="lbl" x="70" y="316">closed vessel, shake daily</text></g>
<path d="M330 60 h120 l-40 220 h-40 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="382" y="280" width="16" height="30" fill="var(--mute)"/>
<rect id="pc-tap" x="372" y="292" width="36" height="8" rx="3" fill="var(--patho)"/>
<g class="on1"><path d="M346 130 h88 l-24 136 h-40 z" fill="#c9a36a"/>
<g fill="#7a5a2a">''' + ''.join('<circle cx="%d" cy="%d" r="3"/>' % (360 + (k % 6) * 12, 150 + (k // 6) * 22) for k in range(30)) + '''</g></g>
<text class="lbl on1 off2" x="466" y="190">moistened drug</text><text class="lbl m on1 off2" x="466" y="210">(imbibition ~4 h)</text>
<g class="on2"><rect x="344" y="122" width="92" height="6" fill="#fff" stroke="var(--mute)"/>
<path d="M336 90 h108 l-6 32 h-96 z" fill="#e7c76a" opacity=".75"/></g>
<text class="lbl on2 off3" x="466" y="190">packed and covered</text><text class="lbl on2 off3" x="466" y="210">with menstruum</text><text class="lbl m on2 off3" x="466" y="230">outlet closed ~24 h</text>
<g class="on3"><circle class="drip" cx="390" cy="318" r="4" fill="#c9962a"/><circle class="drip u2" cx="390" cy="318" r="4" fill="#c9962a"/>
<path d="M440 40 v30" stroke="#e7c76a" stroke-width="6"/><text class="lbl" x="452" y="50">fresh menstruum</text></g>
<path d="M350 330 h80 v24 h-80 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect id="pc-rec" x="352" y="344" width="76" height="8" fill="#c9962a" opacity="0"/>
<text class="lbl on3" x="470" y="300" style="fill:#c46a10">percolate collected</text>
<text class="lbl on4" x="466" y="190" style="fill:#3a8a3a">press marc,</text><text class="lbl on4" x="466" y="210" style="fill:#3a8a3a">combine, adjust</text>
''')

steamdist = dict(id='steam-distillation', short='Steam distillation',
 title='Steam distillation of volatile oils',
 sub='How oils such as peppermint, clove and eucalyptus oil are obtained.',
 steps=[
  'The plant material (fresh or dried leaves, buds, seeds) is placed in the still with water, or on a grid above it.',
  'Steam passes through the plant material. Volatile oil and water distil together below 100 °C (each contributes vapour pressure), so the oil comes over without being overheated.',
  'The mixed vapour passes into the condenser, where cold water turns it back into liquid.',
  'The distillate collects in the receiver (Florentine flask or Clevenger apparatus). Oil and water do not mix, so the oil forms a separate layer — usually on top; clove oil is heavier and sinks.',
  'The oil layer is separated and dried with anhydrous sodium sulphate. The leftover aromatic water can be used as a flavoured vehicle.'],
 key='Steam distillation suits volatile, water-immiscible, heat-stable oils. Other methods for oils: expression (citrus peel oils), enfleurage (delicate flower oils such as jasmine) and solvent extraction.',
 svg='''
<circle cx="80" cy="250" r="50" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path d="M34 262 a50 50 0 0 0 92 0 z" fill="#cfe3f5"/>
<text class="lbl" x="40" y="330">steam generator</text>
<g fill="#f08a24"><path class="flick" d="M64 316 q6 -16 12 0 z"/><path class="flick u2" d="M82 316 q6 -20 12 0 z"/></g>
<path d="M80 200 v-40 h110 v60" fill="none" stroke="var(--mute)" stroke-width="5"/>
<circle cx="220" cy="250" r="56" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path d="M168 268 a56 56 0 0 0 104 0 z" fill="#cfe3f5"/>
<g fill="#3a8a3a">''' + ''.join('<ellipse cx="%d" cy="%d" rx="9" ry="4" transform="rotate(%d %d %d)"/>' % (190 + (k % 5) * 15, 232 + (k // 5) * 14, (k * 37) % 180, 190 + (k % 5) * 15, 232 + (k // 5) * 14) for k in range(15)) + '''</g>
<text class="lbl" x="180" y="330">plant material + water</text>
<path d="M220 194 v-40 l120 20" fill="none" stroke="var(--mute)" stroke-width="5"/>
<g transform="rotate(10 400 190)"><rect x="330" y="170" width="150" height="34" rx="8" fill="#d9eefb" stroke="var(--mute)" stroke-width="2"/>
<path d="M338 187 h134" stroke="var(--mute)" stroke-width="3"/></g>
<text class="lbl" x="350" y="160">condenser</text>
<g class="on1 off3" fill="#3f8fe0" stroke="#fff" stroke-width="1.5"><circle class="vap2" cx="220" cy="190" r="6"/><circle class="vap2 u2" cx="220" cy="190" r="6"/><circle class="vap2 u3" cx="220" cy="190" r="6"/></g><text class="lbl on1 off3" x="240" y="120" style="fill:#3f73b6">steam + oil vapour</text>
<g class="on2 off4" fill="#3f8fe0" stroke="#fff" stroke-width="1.5"><circle class="cond" cx="350" cy="182" r="6"/><circle class="cond u2" cx="350" cy="182" r="6"/><circle class="cond u3" cx="350" cy="182" r="6"/></g>
<path d="M484 214 v40" stroke="var(--mute)" stroke-width="4"/>
<path d="M454 254 h60 v80 a6 6 0 0 1 -6 6 h-48 a6 6 0 0 1 -6 -6 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect class="on3" x="457" y="300" width="54" height="37" fill="#cfe3f5"/>
<rect class="on3" x="457" y="286" width="54" height="14" fill="#f2c94c"/>
<g class="on3"><text class="lbl" x="522" y="296" style="fill:#b08a10">oil layer</text><text class="lbl" x="522" y="326" style="fill:#3f73b6">water</text></g>
<text class="lbl" x="440" y="360">receiver</text>
<text class="lbl on4" x="300" y="60" style="fill:#3a8a3a">separate oil → dry with anhydrous Na₂SO₄</text>
''')

extraction_css = '''
.flick{animation:flick .5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:bottom}
@keyframes flick{to{transform:scaleY(.7)}}
.u2{animation-delay:.5s}.u3{animation-delay:1s}
.vap{animation:vap 1.8s linear infinite}
@keyframes vap{from{transform:translateY(0);opacity:1}to{transform:translateY(-170px);opacity:0}}
.drop{animation:drop 1s ease-in infinite}
@keyframes drop{from{transform:translateY(0);opacity:1}to{transform:translateY(30px);opacity:0}}
#sx-ch{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0)}
.s2 #sx-ch{transform:scaleY(.95)}.s3 #sx-ch{transform:scaleY(.05)}.s4 #sx-ch{transform:scaleY(.6)}
.s3 #sx-fl{fill:#e0c060}.s4 #sx-fl{fill:#c9962a}
.drip{animation:drip 1.1s ease-in infinite}
@keyframes drip{from{transform:translateY(0);opacity:1}to{transform:translateY(26px);opacity:0}}
.s3 #pc-tap{fill:#2f8f4e}.s3 #pc-rec{opacity:1}
.vap2{animation:vap2 1.6s linear infinite}
@keyframes vap2{from{transform:translate(0,0);opacity:1}to{transform:translate(0,-40px);opacity:0}}
.cond{animation:cond 1.6s linear infinite}
@keyframes cond{from{transform:translate(0,0);opacity:1}to{transform:translate(130px,40px);opacity:0}}
'''

# ------------------------------------------------------------ limit tests
sulphate = dict(id='sulphate', short='Limit test: sulphate',
 title='Limit test for sulphate (IP)',
 sub='Sulphate gives a white turbidity of barium sulphate, compared with a standard.',
 steps=[
  'Test: dissolve the specified amount of sample in water in a Nessler cylinder. Standard: take the prescribed volume of standard sulphate solution in a second cylinder.',
  'Add 2 mL of dilute hydrochloric acid to each. The acid stops other anions (carbonate, phosphate) from precipitating as barium salts.',
  'Dilute both to 45 mL with water.',
  'Add 5 mL of barium sulphate reagent to each and stir: Ba²⁺ + SO₄²⁻ → BaSO₄↓ (white turbidity). The reagent contains barium chloride with a trace of sulphate and alcohol, which seed fine, uniform particles so the turbidity is reproducible.',
  'Stand for 5 minutes, then view down the cylinders against a black background. If the test is no more turbid than the standard, the sample passes.'],
 key='Sulphate test uses HCl (not HNO₃ as in the chloride test) and barium sulphate reagent. Both are compared as turbidity against a black background after 5 minutes.',
 svg='<rect class="on4" x="40" y="30" width="270" height="300" rx="8" fill="#111"/>' + cylinders('so', '#d6ebf7', '#d6ebf7') +
  drops('on1 off2', '+ 2 mL dilute HCl') + drops('on3 off4', '+ 5 mL barium sulphate reagent') + '''
<g class="off1"><text class="lbl" x="330" y="120">Test: sample in water</text><text class="lbl" x="330" y="142">Standard: sulphate standard</text></g>
<g class="on1 off2"><text class="lbl" x="330" y="120">Acid medium:</text><text class="lbl m" x="330" y="142">no BaCO₃ or Ba₃(PO₄)₂</text></g>
<text class="lbl on2 off3" x="330" y="120">dilute to 45 mL</text>
<g class="on3"><text class="big" x="330" y="200">Ba²⁺ + SO₄²⁻ → BaSO₄↓</text><text class="lbl m" x="330" y="224">white turbidity</text></g>
<g class="on4"><text class="lbl" x="330" y="268">stand 5 min, black background</text><text class="lbl" x="330" y="294" style="fill:var(--inorg)">Test ≤ Standard → passes</text></g>
''')

lead = dict(id='lead', short='Limit test: lead',
 title='Limit test for lead (dithizone method)',
 sub='Lead forms a red-violet complex with dithizone that moves into the chloroform layer.',
 steps=[
  'The sample solution is placed in a separating funnel with ammonium citrate (keeps lead in solution and controls pH), potassium cyanide (masks interfering metals such as copper, zinc and iron) and hydroxylamine hydrochloride (keeps iron reduced and protects dithizone from oxidation).',
  'The solution is made alkaline with ammonia; lead reacts with dithizone only in alkaline medium.',
  'A solution of dithizone in chloroform (green) is added and the funnel is shaken.',
  'Lead combines with dithizone to form lead dithizonate, which dissolves in the chloroform layer and turns it red-violet.',
  'The chloroform layer is run off and its colour compared with a layer from a standard lead solution treated the same way. If the test colour is no deeper than the standard, the sample passes.'],
 key='Dithizone (diphenylthiocarbazone) is green in chloroform; lead dithizonate is red-violet. Chloroform is denser than water, so it is the lower layer. Reagents must be lead-free.',
 svg='''
<defs><clipPath id="pbclip"><path d="M200 60 L300 60 L300 80 Q340 190 262 268 L238 268 Q160 190 200 80 Z"/></clipPath></defs>
<g clip-path="url(#pbclip)"><rect x="150" y="120" width="200" height="90" fill="#d6ebf7"/><rect id="pb-chl" class="on2" x="150" y="210" width="200" height="70" fill="#5fae5a"/></g>
<path d="M200 60 L300 60 L300 80 Q340 190 262 268 L238 268 Q160 190 200 80 Z" fill="none" stroke="var(--mute)" stroke-width="3"/>
<rect x="232" y="44" width="36" height="16" rx="3" fill="var(--mute)"/>
<rect x="244" y="268" width="12" height="60" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="232" y="290" width="36" height="8" rx="3" fill="var(--patho)"/>
<text class="lbl" x="200" y="350">separating funnel</text>
<text class="lbl" x="40" y="160">aqueous layer</text><text class="lbl on2" x="40" y="236">chloroform layer</text>
<g class="off2"><text class="lbl" x="350" y="110">+ ammonium citrate</text><text class="lbl" x="350" y="132">+ potassium cyanide (masks Cu, Zn, Fe)</text><text class="lbl" x="350" y="154">+ hydroxylamine HCl</text></g>
<text class="lbl on1 off2" x="350" y="190" style="fill:#3f63d6">+ ammonia → alkaline</text>
<g class="on2 off3"><text class="lbl" x="350" y="110" style="fill:#3a8a3a">+ dithizone in chloroform (green)</text>
<path d="M330 150 q20 20 0 40 q-20 20 0 40" fill="none" stroke="var(--ink)" stroke-width="2"/><text class="lbl" x="350" y="190">shake</text></g>
<g class="on3"><text class="big" x="350" y="130">Pb²⁺ + dithizone</text><text class="big" x="350" y="160">→ lead dithizonate</text><text class="lbl" x="350" y="186" style="fill:#b0306a">red-violet in chloroform</text></g>
<text class="lbl on4" x="350" y="230" style="fill:var(--inorg)">Test colour ≤ standard → passes</text>
''')

heavy = dict(id='heavy-metals', short='Limit test: heavy metals',
 title='Limit test for heavy metals (thioacetamide method)',
 sub='Heavy metals form coloured sulphides, compared with a lead standard.',
 steps=[
  'Test: the sample solution prepared as in the monograph. Standard: the prescribed volume of standard lead solution. Both in Nessler cylinders.',
  'Add acetate buffer pH 3.5 to each. At this pH the metal sulphides give a uniform colour and many other ions do not interfere.',
  'Add thioacetamide reagent, which releases hydrogen sulphide in solution: CH₃CSNH₂ + H₂O → CH₃CONH₂ + H₂S.',
  'Mix, dilute to volume and stand for about 2 minutes. Metals such as Pb, Cu, Hg, Bi, Sb, Sn and Cd form brown–black sulphides: M²⁺ + H₂S → MS + 2H⁺.',
  'View down the cylinders against a white background. If the test colour is no darker than the standard, the sample passes. Results are expressed as ppm of lead.'],
 key='Heavy metals test = sulphide colour test at pH 3.5 (acetate buffer), H₂S from thioacetamide, compared with a lead standard against a white background. Older method: H₂S water.',
 svg='<rect class="on4" x="40" y="30" width="270" height="300" rx="8" fill="#fff" stroke="var(--line)"/>' + cylinders('hm', '#d6ebf7', '#d6ebf7') +
  drops('on1 off2', '+ acetate buffer pH 3.5') + drops('on2 off3', '+ thioacetamide reagent') + '''
<g class="off1"><text class="lbl" x="330" y="120">Test solution</text><text class="lbl" x="330" y="142">Standard: lead solution</text></g>
<text class="lbl on1 off2" x="330" y="120">pH 3.5</text>
<g class="on2"><text class="lbl" x="330" y="160">CH₃CSNH₂ + H₂O →</text><text class="lbl" x="330" y="182">CH₃CONH₂ + H₂S</text></g>
<g class="on3"><text class="big" x="330" y="230">M²⁺ + H₂S → MS↓</text><text class="lbl m" x="330" y="252">brown–black sulphides</text></g>
<g class="on4"><text class="lbl" x="330" y="290">white background</text><text class="lbl" x="330" y="314" style="fill:var(--inorg)">Test ≤ Standard → passes</text></g>
''')

modified = dict(id='modified-limit', short='Modified limit tests',
 title='Modified limit tests for chloride and sulphate',
 sub='Example: chloride in potassium permanganate, whose purple colour would hide the opalescence.',
 steps=[
  'Potassium permanganate solution is deep purple, so the faint white opalescence of AgCl could not be seen. The standard test must be modified to remove the interference first.',
  'The solution is warmed and ethanol is added gradually. Permanganate is reduced: the purple colour disappears and a brown precipitate of manganese dioxide (MnO₂) forms.',
  'The mixture is filtered. The MnO₂ stays on the filter paper and a colourless filtrate is collected.',
  'The colourless filtrate is then used for the usual chloride limit test: dilute nitric acid, 1 mL of 0.1 M silver nitrate, 5 minutes, and comparison with the standard.',
  'Other modifications: carbonates and bicarbonates need extra acid to neutralise them; insoluble substances are shaken with water and filtered; coloured or reacting substances are treated as the monograph directs. For sulphate, dilute HCl is used and the barium sulphate reagent test follows.'],
 key='A modified limit test removes or neutralises whatever interferes (colour, insolubility, alkalinity, reaction with the reagent) before the standard test is done. Always follow the individual monograph.',
 svg='''
<path d="M40 120 h130 l-8 170 a8 8 0 0 1 -8 8 h-98 a8 8 0 0 1 -8 -8 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path id="md-b1" d="M46 170 h118 l-6 120 a6 6 0 0 1 -6 6 h-94 a6 6 0 0 1 -6 -6 z" fill="#8e2a9e"/>
<g class="on1 off3" fill="#7a4a1a">''' + ''.join('<circle cx="%d" cy="%d" r="4"/>' % (64 + (k % 7) * 14, 280 - (k // 7) * 8) for k in range(14)) + '''</g>
<text class="lbl" x="60" y="320">KMnO₄ solution</text>
<g class="on1 off2"><text class="lbl" x="60" y="100" style="fill:#c46a10">+ ethanol, warm</text></g>
<g class="on2"><path d="M250 120 h120 l-50 60 h-20 z" fill="none" stroke="var(--mute)" stroke-width="2"/><path d="M262 126 h96 l-44 50 h-8 z" fill="#f4f1ea" stroke="#c9b48a"/>
<g fill="#7a4a1a"><circle cx="300" cy="150" r="4"/><circle cx="314" cy="146" r="4"/><circle cx="324" cy="152" r="4"/><circle cx="308" cy="160" r="4"/></g>
<rect x="306" y="180" width="8" height="40" fill="var(--glass)" stroke="var(--mute)"/>
<circle class="drip" cx="310" cy="226" r="3.5" fill="#d6ebf7"/>
<path d="M260 240 h100 v70 a6 6 0 0 1 -6 6 h-88 a6 6 0 0 1 -6 -6 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="263" y="276" width="94" height="37" fill="#eef6fb"/>
<text class="lbl" x="250" y="340">colourless filtrate</text><text class="lbl m" x="380" y="150">MnO₂ on filter</text></g>
<g class="on3"><rect x="480" y="60" width="56" height="250" rx="6" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="484" y="100" width="48" height="206" fill="#e9eef1"/><rect x="484" y="100" width="48" height="206" fill="#fff" opacity=".55"/>
<text class="lbl" x="440" y="340">standard chloride test</text><text class="lbl" x="440" y="46" style="fill:var(--inorg)">+ HNO₃ + AgNO₃</text></g>
<g class="on4"><rect x="180" y="12" width="290" height="34" rx="6" fill="var(--card)" stroke="var(--inorg)"/><text class="lbl" x="192" y="34">Remove interference → then standard test</text></g>
''')

limit_css = '''
.so-lq,.hm-lq{transform-box:fill-box;transform-origin:center bottom;transform:scaleY(.38)}
.s2 .so-lq{transform:scaleY(.9)}
.s3 .so-lq{transform:scaleY(1)}
.s3 .hm-lq{transform:scaleY(1)}
.s3 .so-op.t{opacity:.6}.s3 .so-op.st{opacity:.92}.s3 .so-liq{fill:#b9cdd9}
.s4 .so-liq{fill:#2b3a44}.s4 .so-op.t{opacity:.35}.s4 .so-op.st{opacity:.6}
.s3 .hm-liq.t{fill:#d7c09a}.s3 .hm-liq.st{fill:#a8804e}
.s1 #md-b1{fill:#8a5a3a}.s2 #md-b1{fill:#c9b48a}
.s3 #pb-chl{fill:#c2306a}
.drip{animation:drip 1.1s ease-in infinite}
@keyframes drip{from{transform:translateY(0);opacity:1}to{transform:translateY(46px);opacity:0}}
'''
