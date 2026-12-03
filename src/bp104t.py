from notes import notes_page
from exam_qs import E104
from quizzes import Q104

# ------------------------------------------------------------------ plates
transport = dict(id='membrane-transport', short='Membrane transport',
 title='Transport across the cell membrane',
 sub='Passive, active and vesicular transport, side by side.',
 steps=[
  'The plasma membrane is a phospholipid bilayer with embedded proteins. It is selectively permeable, and the concentrations of many substances differ across it.',
  'Simple diffusion: small non-polar molecules such as O₂ and CO₂ cross the lipid bilayer directly, from high to low concentration. No carrier, no ATP.',
  'Facilitated diffusion: glucose cannot cross lipid, so a carrier protein (GLUT) moves it down its gradient. Still passive: no ATP is used.',
  'Primary active transport: the Na⁺/K⁺ ATPase splits ATP to pump 3 Na⁺ out and 2 K⁺ in, both against their gradients. This keeps the cell interior low in Na⁺ and high in K⁺.',
  'Secondary active transport: SGLT lets Na⁺ flow in down the gradient made by the pump and uses that energy to carry glucose in with it (co-transport, or symport).',
  'Vesicular transport: in endocytosis the membrane wraps around a particle and pinches off a vesicle (phagocytosis for solids, pinocytosis for fluid). Exocytosis is the reverse.'],
 key='Passive = down the gradient, no ATP (simple diffusion, facilitated diffusion, osmosis, filtration). Active = against the gradient, uses ATP directly (primary) or an ion gradient (secondary).',
 svg='''
<rect width="640" height="150" fill="var(--soft)"/>
<rect y="190" width="640" height="170" fill="var(--cell)"/>
<rect y="150" width="640" height="40" fill="var(--mem)"/>
<g fill="var(--memd)">''' + ''.join('<circle cx="%d" cy="155" r="4"/><circle cx="%d" cy="185" r="4"/>' % (x, x) for x in range(8, 640, 16)) + '''</g>
<text class="lbl m" x="10" y="20">Outside (ECF)</text><text class="lbl m" x="10" y="352">Inside (ICF)</text>
<g fill="var(--pharm)"><circle cx="50" cy="60" r="5"/><circle cx="80" cy="90" r="5"/><circle cx="60" cy="120" r="5"/><circle cx="95" cy="50" r="5"/>
<g id="mt-o1"><circle cx="70" cy="110" r="5"/></g><g id="mt-o2"><circle cx="100" cy="130" r="5"/></g></g>
<circle cx="80" cy="250" r="5" fill="var(--pharm)"/>
<text class="lbl" x="44" y="34" style="fill:var(--pharm)">O₂</text>
<rect x="176" y="140" width="28" height="60" rx="8" fill="var(--inorg)" fill-opacity=".35" stroke="var(--inorg)" stroke-width="2"/>
<g id="mt-glu"><use href="#hx" x="190" y="110"/></g><use href="#hx" x="214" y="70"/><use href="#hx" x="170" y="60"/>
<rect x="296" y="136" width="34" height="68" rx="8" fill="#f08a24" fill-opacity=".3" stroke="#f08a24" stroke-width="2"/>
<g id="mt-na" font-size="12" font-weight="700" fill="#8a4fae"><text x="290" y="236">Na⁺</text><text x="316" y="252">Na⁺</text><text x="296" y="270">Na⁺</text></g>
<g id="mt-k" font-size="12" font-weight="700" fill="#2f8f4e"><text x="294" y="106">K⁺</text><text x="318" y="92">K⁺</text></g>
<text class="lbl on3" x="336" y="216" style="fill:#c46a10">ATP→ADP</text>
<rect x="418" y="140" width="28" height="60" rx="8" fill="var(--inorg)" fill-opacity=".35" stroke="var(--inorg)" stroke-width="2"/>
<g id="mt-sg"><text x="404" y="112" font-size="12" font-weight="700" fill="#8a4fae">Na⁺</text><use href="#hx" x="446" y="106"/></g>
<g id="mt-big"><circle cx="572" cy="100" r="16" fill="var(--patho)" fill-opacity=".6"/></g>
<circle class="on5" cx="572" cy="262" r="24" fill="none" stroke="var(--memd)" stroke-width="5"/>
<g class="lbl" font-size="13">
<text class="on1" x="34" y="306">Simple</text><text class="on1" x="34" y="322">diffusion</text>
<text class="on2" x="150" y="306">Facilitated</text><text class="on2" x="150" y="322">diffusion</text>
<text class="on3" x="280" y="306">Na⁺/K⁺</text><text class="on3" x="280" y="322">pump</text>
<text class="on4" x="390" y="306">Co-transport</text><text class="on4" x="390" y="322">(SGLT)</text>
<text class="on5" x="530" y="306">Endocytosis</text></g>
''')

muscle = dict(id='muscle-contraction', short='Muscle contraction',
 title='Neuromuscular junction and muscle contraction',
 sub='From a nerve impulse to the sliding of actin over myosin.',
 steps=[
  'A nerve impulse reaches the axon terminal of the motor neuron. Voltage-gated Ca²⁺ channels open and Ca²⁺ enters the terminal.',
  'Vesicles release acetylcholine (ACh) into the synaptic cleft. ACh binds nicotinic receptors on the motor end plate, producing an end-plate potential and then a muscle action potential.',
  'The action potential spreads along the sarcolemma and down the T-tubules, so the sarcoplasmic reticulum (SR) releases Ca²⁺.',
  'Ca²⁺ binds troponin C, tropomyosin shifts, and the binding sites on actin are exposed. Myosin heads attach to actin, forming cross-bridges.',
  'Power stroke: the heads pivot and pull actin towards the M line as ADP and Pi are released. Z lines move closer; the I band and H zone shorten, the A band stays the same.',
  'ATP binds the myosin head and it detaches. Relaxation: acetylcholinesterase breaks down ACh, and Ca²⁺ is pumped back into the SR, so tropomyosin covers actin again.'],
 key='Sliding filament theory: filaments do not shorten, they slide. ATP is needed both to detach myosin and to pump Ca²⁺ back; that is why muscles lock in rigor mortis when ATP runs out.',
 svg='''
<rect x="40" y="30" width="190" height="90" rx="40" fill="var(--pharm)" fill-opacity=".18" stroke="var(--pharm)" stroke-width="2"/>
<text class="lbl" x="70" y="22">Axon terminal</text>
<g fill="var(--card)" stroke="var(--pharm)"><circle cx="90" cy="80" r="11"/><circle cx="130" cy="92" r="11"/><circle cx="170" cy="80" r="11"/><circle cx="120" cy="60" r="11"/></g>
<g class="on1" fill="#f08a24"><circle cx="90" cy="134" r="4"/><circle cx="112" cy="138" r="4"/><circle cx="134" cy="132" r="4"/><circle cx="156" cy="138" r="4"/><circle cx="178" cy="134" r="4"/></g>
<text class="lbl on1 off3" x="236" y="140" style="fill:#c46a10">ACh</text>
<rect x="20" y="150" width="290" height="190" fill="var(--blood)"/>
<g fill="var(--patho)"><rect x="80" y="146" width="10" height="10"/><rect x="120" y="146" width="10" height="10"/><rect x="160" y="146" width="10" height="10"/><rect x="200" y="146" width="10" height="10"/></g>
<text class="lbl m" x="30" y="174">Motor end plate (nicotinic receptors)</text>
<text class="lbl m" x="30" y="332">Muscle fibre</text>
<g class="on2"><path d="M40 200 h220" stroke="var(--patho)" stroke-width="3"/><path d="M260 200 l-10 -6 v12 z" fill="var(--patho)"/><text class="lbl" x="40" y="222" style="fill:var(--patho)">action potential → T-tubules</text></g>
<text class="lbl on3" x="40" y="262">Ca²⁺ → troponin C</text><text class="lbl on3" x="40" y="282">tropomyosin moves</text>
<text class="lbl on4 off5" x="40" y="306" style="fill:var(--pharm)">power stroke: ADP + Pi out</text>
<text class="lbl on5" x="40" y="306" style="fill:var(--inorg)">ATP binds → detach, relax</text>
<rect x="340" y="120" width="280" height="16" rx="4" fill="var(--inorg)" fill-opacity=".3"/>
<text class="lbl" x="344" y="112">Sarcoplasmic reticulum</text>
<g class="on2 off5" fill="var(--inorg)" font-size="11" font-weight="700"><text x="380" y="156">Ca²⁺</text><text x="450" y="160">Ca²⁺</text><text x="520" y="156">Ca²⁺</text><text x="580" y="160">Ca²⁺</text></g>
<rect x="400" y="200" width="160" height="10" rx="5" fill="var(--patho)"/><rect x="400" y="240" width="160" height="10" rx="5" fill="var(--patho)"/>
<g id="mc-heads" stroke="var(--patho)" stroke-width="3">''' + ''.join('<line x1="%d" y1="200" x2="%d" y2="190"/><line x1="%d" y1="250" x2="%d" y2="260"/>' % (x, x + (6 if x < 480 else -6), x, x + (6 if x < 480 else -6)) for x in (412, 432, 452, 508, 528, 548)) + '''</g>
<line x1="480" y1="186" x2="480" y2="266" stroke="var(--mute)" stroke-dasharray="3 3"/>
<g id="mc-z1"><line x1="340" y1="170" x2="340" y2="280" stroke="var(--ink)" stroke-width="4"/><rect x="340" y="182" width="120" height="6" fill="var(--pharm)"/><rect x="340" y="222" width="120" height="6" fill="var(--pharm)"/><rect x="340" y="262" width="120" height="6" fill="var(--pharm)"/></g>
<g id="mc-z2"><line x1="620" y1="170" x2="620" y2="280" stroke="var(--ink)" stroke-width="4"/><rect x="500" y="182" width="120" height="6" fill="var(--pharm)"/><rect x="500" y="222" width="120" height="6" fill="var(--pharm)"/><rect x="500" y="262" width="120" height="6" fill="var(--pharm)"/></g>
<text class="lbl m" x="330" y="300">Z</text><text class="lbl m" x="614" y="300">Z</text><text class="lbl m" x="472" y="300">M</text>
<text class="lbl" x="350" y="330" style="fill:var(--pharm)">actin (thin)</text><text class="lbl" x="490" y="330" style="fill:var(--patho)">myosin (thick)</text>
''')

coag = dict(id='coagulation', short='Blood clotting',
 title='Haemostasis and the coagulation cascade',
 sub='How a cut blood vessel is sealed in four overlapping stages.',
 steps=[
  'A blood vessel is injured. Collagen under the endothelium is exposed and blood starts to leak out.',
  'Vascular spasm: smooth muscle in the vessel wall contracts within seconds, narrowing the vessel and reducing blood loss.',
  'Platelet plug: platelets stick to exposed collagen through von Willebrand factor, become activated, release ADP and thromboxane A₂, and recruit more platelets (aggregation).',
  'Coagulation cascade: the extrinsic pathway (tissue factor + VII) and the intrinsic pathway (XII → XI → IX, with VIII) both activate factor X. Xa with Va and Ca²⁺ converts prothrombin (II) into thrombin.',
  'Thrombin converts soluble fibrinogen (I) into insoluble fibrin threads, which mesh through the platelet plug. Factor XIII cross-links the fibrin into a stable clot.',
  'After repair the clot retracts, and plasmin (formed from plasminogen) breaks down fibrin: fibrinolysis. Drugs: heparin and warfarin block clotting factors, aspirin blocks platelets.'],
 key='Vitamin K-dependent factors: II, VII, IX and X (remember "1972"). Calcium is factor IV. Haemophilia A lacks factor VIII; haemophilia B lacks factor IX.',
 svg='''
<rect x="0" y="30" width="400" height="260" fill="#fbe6e6"/>
<g id="co-top"><rect x="0" y="30" width="400" height="44" fill="var(--blood)" stroke="var(--line)"/></g>
<g id="co-bot"><rect x="0" y="246" width="250" height="44" fill="var(--blood)" stroke="var(--line)"/><rect x="310" y="246" width="90" height="44" fill="var(--blood)" stroke="var(--line)"/>
<rect x="250" y="286" width="60" height="6" fill="#d9a441"/></g>
<g class="flow" fill="#d23a4a"><ellipse cx="60" cy="120" rx="13" ry="6"/><ellipse cx="160" cy="190" rx="13" ry="6"/><ellipse cx="260" cy="130" rx="13" ry="6"/><ellipse cx="340" cy="200" rx="13" ry="6"/></g>
<g class="off2" fill="#d23a4a"><ellipse class="leak" cx="280" cy="300" rx="9" ry="5"/><ellipse class="leak d2" cx="270" cy="300" rx="9" ry="5"/></g>
<text class="lbl" x="230" y="320">injury: collagen exposed</text>
<text class="lbl m" x="10" y="20">Blood vessel</text>
<text class="lbl on1 off2" x="10" y="350" style="fill:var(--patho)">vascular spasm: vessel narrows</text>
<g class="on2" fill="#f3b8c0" stroke="var(--patho)"><ellipse cx="262" cy="244" rx="12" ry="6"/><ellipse cx="282" cy="240" rx="12" ry="6"/><ellipse cx="300" cy="246" rx="12" ry="6"/><ellipse cx="272" cy="252" rx="12" ry="6"/><ellipse cx="292" cy="254" rx="12" ry="6"/><ellipse cx="280" cy="230" rx="12" ry="6"/></g>
<text class="lbl on2 off4" x="10" y="350" style="fill:var(--patho)">platelet plug (vWF, ADP, TXA₂)</text>
<g class="on4" stroke="#d9a441" stroke-width="2"><line x1="246" y1="222" x2="318" y2="262"/><line x1="244" y1="262" x2="318" y2="226"/><line x1="256" y1="214" x2="300" y2="268"/><line x1="306" y1="214" x2="262" y2="270"/></g>
<text class="lbl on4" x="10" y="350" style="fill:#b07a10">fibrin mesh → stable clot</text>
<g class="on3" font-size="12">
<rect x="414" y="30" width="100" height="40" rx="4" fill="var(--card)" stroke="var(--line)"/><text x="422" y="47" class="lbl">Extrinsic</text><text x="422" y="63" class="lbl m">TF + VII</text>
<rect x="528" y="30" width="104" height="40" rx="4" fill="var(--card)" stroke="var(--line)"/><text x="536" y="47" class="lbl">Intrinsic</text><text x="536" y="63" class="lbl m">XII→XI→IX+VIII</text>
<path d="M464 70 L520 100 M580 70 L524 100" stroke="var(--ink)" stroke-width="2"/>
<rect x="470" y="100" width="110" height="30" rx="4" fill="var(--pharm)"/><text x="480" y="120" font-size="13" fill="#fff" font-weight="700">X → Xa (+Va)</text>
<line x1="525" y1="130" x2="525" y2="150" stroke="var(--ink)" stroke-width="2"/>
<text class="lbl" x="452" y="168">Prothrombin → Thrombin</text>
<line x1="525" y1="176" x2="525" y2="196" stroke="var(--ink)" stroke-width="2"/></g>
<text class="lbl on4" x="440" y="214">Fibrinogen → Fibrin</text>
<text class="lbl on4" x="460" y="236" style="fill:var(--mute)">XIII cross-links</text>
<g class="on5"><text class="lbl" x="420" y="290" style="fill:var(--inorg)">Plasminogen → Plasmin</text><text class="lbl" x="420" y="310" style="fill:var(--inorg)">dissolves fibrin</text></g>
''')

inflam = dict(id='inflammation', short='Inflammation',
 title='Acute inflammation: vascular and cellular events',
 sub='How neutrophils leave a blood vessel to reach bacteria in the tissue.',
 steps=[
  'Bacteria enter the tissue. Resident macrophages and mast cells sense them and release mediators such as histamine, prostaglandins and cytokines (IL-1, TNF-α).',
  'Vascular changes: arterioles dilate (redness, heat) and venules become leaky, so protein-rich fluid escapes into the tissue (swelling). Blood flow slows (stasis).',
  'Margination and rolling: neutrophils move to the edge of the vessel and roll along the endothelium, held loosely by selectins.',
  'Adhesion: integrins on the neutrophil bind firmly to ICAM-1 on the endothelium, and the cell stops.',
  'Transmigration (diapedesis): the neutrophil squeezes between endothelial cells and crosses the basement membrane into the tissue.',
  'Chemotaxis and phagocytosis: it moves towards bacterial products and C5a, engulfs the bacteria and kills them with enzymes and oxygen radicals.'],
 key='Cardinal signs: rubor (redness), calor (heat), tumor (swelling), dolor (pain) and functio laesa (loss of function). Neutrophils dominate acute inflammation; macrophages and lymphocytes dominate chronic inflammation.',
 svg='''
<rect x="0" y="20" width="640" height="24" fill="var(--blood)" stroke="var(--line)"/>
<g id="in-lum"><rect x="0" y="44" width="640" height="156" fill="#fbe6e6"/></g>
<rect x="0" y="200" width="640" height="10" fill="var(--patho)" fill-opacity=".5"/>
<g stroke="var(--bg)" stroke-width="2">''' + ''.join('<line x1="%d" y1="200" x2="%d" y2="210"/>' % (x, x) for x in range(40, 640, 60)) + '''</g>
<rect x="0" y="210" width="640" height="150" fill="var(--cell)"/>
<text class="lbl m" x="10" y="14">Venule</text><text class="lbl m" x="10" y="352">Tissue</text>
<g class="flow" fill="#d23a4a"><ellipse cx="80" cy="100" rx="13" ry="6"/><ellipse cx="240" cy="150" rx="13" ry="6"/><ellipse cx="420" cy="90" rx="13" ry="6"/><ellipse cx="560" cy="160" rx="13" ry="6"/></g>
<g id="in-bac" class="off5" fill="var(--inorg)"><rect x="470" y="290" width="18" height="8" rx="4"/><rect x="496" y="300" width="18" height="8" rx="4" transform="rotate(30 505 304)"/><rect x="480" y="312" width="18" height="8" rx="4"/></g>
<text class="lbl off5" x="526" y="300" style="fill:var(--inorg)">bacteria</text>
<g fill="var(--patho)" opacity=".8"><circle cx="120" cy="290" r="10"/><text class="lbl" x="136" y="295">mast cell</text></g>
<g class="on1 off3" fill="#8fb7e8"><circle class="drip" cx="180" cy="214" r="4"/><circle class="drip d2" cx="380" cy="214" r="4"/><circle class="drip" cx="560" cy="214" r="4"/></g>
<text class="lbl on1 off2" x="200" y="250" style="fill:var(--pharm)">vasodilation + leaky venule → oedema</text>
<g transform="translate(70,100)"><g id="in-n"><circle r="17" fill="#eef" stroke="var(--pharm)" stroke-width="2"/><path d="M-8 -2 q4 -8 8 0 q4 8 8 0" fill="none" stroke="#7a5ac8" stroke-width="4" stroke-linecap="round"/>
<g class="on5" fill="var(--inorg)"><rect x="-6" y="5" width="9" height="4" rx="2"/><rect x="2" y="-12" width="9" height="4" rx="2"/></g></g></g>
<text class="lbl on2 off3" x="150" y="240" style="fill:var(--pharm)">rolling (selectins)</text>
<text class="lbl on3 off4" x="200" y="240" style="fill:var(--pharm)">firm adhesion (integrins–ICAM-1)</text>
<text class="lbl on4 off5" x="356" y="250" style="fill:var(--pharm)">diapedesis</text>
<text class="lbl on5" x="300" y="340" style="fill:var(--pharm)">chemotaxis → phagocytosis</text>
''')

ecg = dict(id='conduction-ecg', short='Heart conduction + ECG',
 title='Conduction system of the heart and the ECG',
 sub='Follow one heartbeat from the SA node to the ventricles, and watch the ECG trace build.',
 steps=[
  'The SA node in the wall of the right atrium fires on its own about 70–80 times a minute. It is the natural pacemaker of the heart.',
  'The impulse spreads across both atria, which depolarise and contract. On the ECG this is the P wave.',
  'The AV node delays the impulse by about 0.1 s so the atria finish emptying into the ventricles. On the ECG this is the flat PR segment.',
  'The impulse races down the bundle of His, the right and left bundle branches and the Purkinje fibres, so the ventricles depolarise together. On the ECG this is the QRS complex.',
  'The ventricles contract and then repolarise: the ST segment and the T wave. Atrial repolarisation is hidden inside the QRS complex.',
  'Autonomic control: sympathetic nerves (noradrenaline on β1 receptors) raise heart rate and force; the vagus nerve (ACh on M2 receptors) slows the SA node and AV conduction.'],
 key='Normal values: PR interval 0.12–0.20 s, QRS under 0.12 s, heart rate 60–100 bpm. A long PR means AV block; a wide QRS means slow ventricular conduction.',
 svg='''
<path d="M150 40 C 90 40, 60 90, 70 150 C 80 230, 140 300, 165 330 C 190 300, 260 230, 270 150 C 280 90, 240 40, 185 44 Z" fill="var(--blood)" stroke="var(--patho)" stroke-width="2"/>
<line x1="70" y1="150" x2="270" y2="150" stroke="var(--patho)" stroke-opacity=".5" stroke-width="2"/>
<line x1="167" y1="150" x2="165" y2="330" stroke="var(--patho)" stroke-opacity=".5" stroke-width="2"/>
<text class="lbl m" x="92" y="120">RA</text><text class="lbl m" x="216" y="120">LA</text><text class="lbl m" x="100" y="230">RV</text><text class="lbl m" x="210" y="230">LV</text>
<path class="on1 off2" d="M150 40 C 90 40, 60 90, 70 150 L 270 150 C 280 90, 240 40, 185 44 Z" fill="var(--pharm)" fill-opacity=".25"/>
<path class="on3 off5" d="M70 150 C 80 230, 140 300, 165 330 C 190 300, 260 230, 270 150 Z" fill="var(--pharm)" fill-opacity=".25"/>
<circle id="ec-sa" cx="118" cy="62" r="9" fill="#f08a24"/><text class="lbl" x="20" y="60">SA node</text>
<circle id="ec-av" cx="160" cy="146" r="8" fill="var(--card)" stroke="#f08a24" stroke-width="3"/><text class="lbl" x="178" y="168">AV node</text>
<g id="ec-his" stroke="#f08a24" stroke-width="3" fill="none" opacity=".35"><path d="M160 154 V190"/><path d="M160 190 C 140 230, 130 270, 158 318"/><path d="M162 190 C 190 230, 200 270, 172 318"/><path d="M150 300 C 110 270, 85 220, 84 170 M178 300 C 230 270, 250 220, 254 170"/></g>
<text class="lbl" x="20" y="262">His bundle →</text><text class="lbl" x="20" y="280">Purkinje fibres</text>
<g stroke="var(--line)">''' + ''.join('<line x1="%d" y1="90" x2="%d" y2="300"/>' % (x, x) for x in range(320, 640, 20)) + ''.join('<line x1="320" y1="%d" x2="630" y2="%d"/>' % (y, y) for y in range(90, 310, 20)) + '''</g>
<line x1="320" y1="230" x2="340" y2="230" stroke="var(--ink)" stroke-width="3"/>
<g fill="none" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round">
<path class="on1" d="M340 230 L355 230 Q372 204 390 230"/>
<path class="on2" d="M390 230 L420 230"/>
<path class="on3" d="M420 230 L428 242 L438 130 L448 258 L456 230"/>
<path class="on4" d="M456 230 L482 230 Q507 192 532 230 L620 230"/></g>
<text class="lbl on1" x="364" y="196" style="fill:var(--pharm)">P</text>
<text class="lbl on2" x="392" y="250">PR</text>
<text class="lbl on3" x="428" y="120" style="fill:var(--pharm)">QRS</text>
<text class="lbl on4" x="500" y="186" style="fill:var(--pharm)">T</text>
<text class="lbl m" x="330" y="80">ECG (lead II)</text>
<g class="on5"><text class="lbl" x="330" y="326" style="fill:var(--patho)">Sympathetic (β1): rate ↑, force ↑</text><text class="lbl" x="330" y="346" style="fill:var(--pharm)">Vagus (M2): rate ↓, AV conduction ↓</text></g>
''')

transport['svg'] = '<defs><g id="hx"><polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#f2b632" stroke="#b9820f"/></g></defs>' + transport['svg']

css = '''
#mt-o1,#mt-o2,#mt-glu,#mt-na,#mt-k,#mt-sg,#mt-big,#mc-z1,#mc-z2,#co-top,#co-bot,#in-n{transform:none}
.s1 #mt-o1{transform:translateY(150px)}.s1 #mt-o2{transform:translateY(110px)}
.s2 #mt-glu{transform:translateY(130px)}
.s3 #mt-na{transform:translateY(-160px)}.s3 #mt-k{transform:translateY(150px)}
.s4 #mt-sg{transform:translateY(140px)}
.s5 #mt-big{transform:translateY(162px)}
.s3 #mc-heads{stroke:#f08a24}
.s4 #mc-z1{transform:translateX(34px)}.s4 #mc-z2{transform:translateX(-34px)}
.s5 #mc-z1,.s5 #mc-z2{transform:none}.s5 #mc-heads{stroke:var(--patho)}
.s1 #co-top{transform:translateY(18px)}.s1 #co-bot{transform:translateY(-18px)}
.s5 #co-top,.s5 #co-bot{transform:none}
.leak{animation:leak 1.4s linear infinite}.d2{animation-delay:.7s}
@keyframes leak{from{transform:translateY(-40px);opacity:1}to{transform:translateY(40px);opacity:0}}
.drip{animation:drip 1.2s ease-in infinite}
@keyframes drip{from{transform:translateY(0);opacity:1}to{transform:translateY(40px);opacity:0}}
.s2 #in-n{transform:translate(150px,82px)}
.s3 #in-n{transform:translate(230px,82px)}
.s4 #in-n{transform:translate(260px,140px)}
.s5 #in-n{transform:translate(400px,200px)}
#ec-sa{animation:pulse 1s ease-in-out infinite alternate}
@keyframes pulse{to{opacity:.4}}
.s3 #ec-his{opacity:1}.s5 #ec-his{opacity:.35}
'''

# ------------------------------------------------------------------ notes
U1 = '''
<h3>Definitions and scope</h3>
<ul>
<li><b>Anatomy</b>: study of the structure of the body and the relationship between its parts (gross anatomy, histology, cytology).</li>
<li><b>Physiology</b>: study of how body parts function and work together.</li>
<li><b>Pathophysiology</b>: study of the disordered functions that cause, or result from, disease. It links normal physiology to symptoms and is the basis for choosing therapy.</li>
</ul>

<h3>Levels of structural organisation</h3>
<p>Chemical (atoms, molecules) → cellular (cells) → tissue (similar cells with a common function) → organ (two or more tissue types) → system (related organs) → organism.</p>
<p><b>Body systems (11):</b> integumentary, skeletal, muscular, nervous, endocrine, cardiovascular, lymphatic and immune, respiratory, digestive, urinary and reproductive.</p>

<h3>Basic life processes</h3>
<p>Metabolism (catabolism + anabolism), responsiveness, movement, growth, differentiation and reproduction.</p>

<h3>Homeostasis and feedback systems</h3>
<div class="def"><b>Definition</b>Homeostasis is the maintenance of a relatively stable internal environment (temperature, pH, glucose, blood pressure, water and electrolytes) despite changes outside.</div>
<p><b>Components of a feedback system:</b></p>
<ol><li><b>Receptor</b>: senses a change in a controlled condition (stimulus).</li><li><b>Control centre</b>: usually the brain; compares the input with the set point and sends output.</li><li><b>Effector</b>: muscle or gland that produces the response.</li></ol>
<table><tr><th>Type</th><th>What it does</th><th>Examples</th></tr>
<tr><td>Negative feedback</td><td>Reverses the original change; most common</td><td>Blood pressure (baroreceptor reflex), body temperature, blood glucose (insulin/glucagon)</td></tr>
<tr><td>Positive feedback</td><td>Strengthens the original change until an event ends it</td><td>Childbirth (oxytocin), blood clotting, milk ejection</td></tr></table>

<h3>Basic anatomical terminology</h3>
<p><b>Anatomical position:</b> standing upright, facing forward, arms at the sides, palms facing forward, feet flat.</p>
<p><b>Planes:</b> sagittal (divides right and left; midsagittal = equal halves), frontal or coronal (front and back), transverse (upper and lower), oblique.</p>
<table><tr><th>Term</th><th>Meaning</th><th>Opposite</th></tr>
<tr><td>Superior (cranial)</td><td>towards the head</td><td>Inferior (caudal)</td></tr>
<tr><td>Anterior (ventral)</td><td>front</td><td>Posterior (dorsal)</td></tr>
<tr><td>Medial</td><td>nearer the midline</td><td>Lateral</td></tr>
<tr><td>Proximal</td><td>nearer the point of attachment of a limb</td><td>Distal</td></tr>
<tr><td>Superficial</td><td>towards the surface</td><td>Deep</td></tr></table>

<h3>Structure and functions of the cell</h3>
<table><tr><th>Part</th><th>Function</th></tr>
<tr><td>Plasma membrane</td><td>Phospholipid bilayer with proteins (fluid mosaic model); selective barrier, receptors, transport</td></tr>
<tr><td>Nucleus</td><td>Contains DNA; controls cell activity; nucleolus makes ribosomal RNA</td></tr>
<tr><td>Mitochondria</td><td>Aerobic respiration and ATP production ("powerhouse"); have their own DNA</td></tr>
<tr><td>Ribosomes</td><td>Protein synthesis</td></tr>
<tr><td>Rough ER</td><td>Has ribosomes; makes proteins for secretion and membranes</td></tr>
<tr><td>Smooth ER</td><td>Lipid and steroid synthesis, drug detoxification (liver), Ca²⁺ storage (SR in muscle)</td></tr>
<tr><td>Golgi apparatus</td><td>Modifies, packages and sorts proteins into vesicles</td></tr>
<tr><td>Lysosomes</td><td>Digestive enzymes; break down worn-out organelles and engulfed material</td></tr>
<tr><td>Peroxisomes</td><td>Break down fatty acids and hydrogen peroxide (catalase)</td></tr>
<tr><td>Cytoskeleton</td><td>Microfilaments, intermediate filaments, microtubules; shape and movement</td></tr>
<tr><td>Centrosome</td><td>Pair of centrioles; organises the mitotic spindle</td></tr>
<tr><td>Cilia and flagella</td><td>Move fluid over the cell surface (cilia) or move the cell (sperm flagellum)</td></tr></table>

<h3>Transport across the cell membrane</h3>
<table><tr><th>Type</th><th>Energy</th><th>Example</th></tr>
<tr><td>Simple diffusion</td><td>Passive</td><td>O₂, CO₂, lipid-soluble drugs</td></tr>
<tr><td>Facilitated diffusion</td><td>Passive, needs carrier or channel</td><td>Glucose by GLUT, ions through channels</td></tr>
<tr><td>Osmosis</td><td>Passive</td><td>Water moves towards higher solute concentration (through aquaporins)</td></tr>
<tr><td>Filtration</td><td>Pressure-driven</td><td>Glomerular filtration in the kidney</td></tr>
<tr><td>Primary active transport</td><td>ATP used directly</td><td>Na⁺/K⁺ ATPase (3 Na⁺ out, 2 K⁺ in), H⁺/K⁺ ATPase</td></tr>
<tr><td>Secondary active transport</td><td>Uses an ion gradient</td><td>SGLT (Na⁺–glucose symport), Na⁺/Ca²⁺ exchanger (antiport)</td></tr>
<tr><td>Vesicular transport</td><td>ATP</td><td>Endocytosis (phagocytosis, pinocytosis, receptor-mediated), exocytosis (neurotransmitter release)</td></tr></table>
{{plate:membrane-transport}}

<h3>Cell division</h3>
<p><b>Cell cycle:</b> interphase (G1 growth, S DNA replication, G2 preparation) → M phase (mitosis + cytokinesis).</p>
<ul>
<li><b>Mitosis</b> (somatic cells, 2 identical diploid daughter cells): prophase (chromosomes condense, spindle forms), metaphase (chromosomes line up at the equator), anaphase (sister chromatids pulled apart), telophase (nuclear envelopes re-form), then cytokinesis.</li>
<li><b>Meiosis</b> (gametes): two divisions give four haploid cells; crossing over in prophase I creates genetic variation.</li>
</ul>

<h3>Cell junctions</h3>
<table><tr><th>Junction</th><th>Function</th><th>Found in</th></tr>
<tr><td>Tight junction</td><td>Seals neighbouring cells, stops leakage</td><td>Intestine, blood–brain barrier</td></tr>
<tr><td>Adherens junction</td><td>Anchors cells via cadherins and actin</td><td>Epithelia</td></tr>
<tr><td>Desmosome</td><td>Strong spot welds via intermediate filaments</td><td>Skin, cardiac muscle</td></tr>
<tr><td>Hemidesmosome</td><td>Anchors cells to the basement membrane</td><td>Basal epidermis</td></tr>
<tr><td>Gap junction</td><td>Channels (connexons) let ions pass between cells</td><td>Cardiac and smooth muscle, neurons</td></tr></table>

<h3>Cell communication (intercellular signalling)</h3>
<table><tr><th>Form</th><th>How it works</th><th>Example</th></tr>
<tr><td>Contact-dependent</td><td>Signal molecule on one cell binds a receptor on the touching cell</td><td>Immune cell recognition, Notch signalling in development</td></tr>
<tr><td>Paracrine</td><td>Local mediator acts on nearby cells</td><td>Histamine, prostaglandins, growth factors</td></tr>
<tr><td>Synaptic</td><td>Neurotransmitter released across a narrow synapse</td><td>Acetylcholine at the neuromuscular junction</td></tr>
<tr><td>Endocrine</td><td>Hormone travels in blood to distant targets</td><td>Insulin, thyroxine, adrenaline</td></tr></table>

<h3>Tissues</h3>
<h4>1. Epithelial tissue: covers surfaces, lines cavities, forms glands</h4>
<table><tr><th>Type</th><th>Location</th><th>Function</th></tr>
<tr><td>Simple squamous</td><td>Alveoli, blood vessel lining (endothelium)</td><td>Diffusion, filtration</td></tr>
<tr><td>Simple cuboidal</td><td>Kidney tubules, gland ducts</td><td>Secretion, absorption</td></tr>
<tr><td>Simple columnar</td><td>Stomach, intestine (with microvilli and goblet cells)</td><td>Absorption, mucus secretion</td></tr>
<tr><td>Pseudostratified ciliated columnar</td><td>Trachea, bronchi</td><td>Moves mucus</td></tr>
<tr><td>Stratified squamous</td><td>Skin (keratinised), mouth, oesophagus, vagina</td><td>Protection</td></tr>
<tr><td>Transitional</td><td>Urinary bladder</td><td>Stretches</td></tr></table>
<h4>2. Connective tissue: supports, binds and protects</h4>
<p>Cells (fibroblasts, macrophages, mast cells, adipocytes) in a matrix of ground substance and fibres (collagen, elastic, reticular). Types: loose (areolar, adipose, reticular), dense (tendons, ligaments), cartilage (hyaline, fibrocartilage, elastic), bone, and blood (fluid connective tissue).</p>
<h4>3. Muscular tissue</h4>
<table><tr><th>Feature</th><th>Skeletal</th><th>Cardiac</th><th>Smooth</th></tr>
<tr><td>Striations</td><td>Yes</td><td>Yes</td><td>No</td></tr>
<tr><td>Nuclei</td><td>Many, peripheral</td><td>One, central</td><td>One, central</td></tr>
<tr><td>Control</td><td>Voluntary</td><td>Involuntary</td><td>Involuntary</td></tr>
<tr><td>Special feature</td><td>Long cylindrical fibres</td><td>Branched, intercalated discs</td><td>Spindle-shaped</td></tr>
<tr><td>Location</td><td>Attached to bones</td><td>Heart</td><td>Walls of hollow organs, vessels</td></tr></table>
<h4>4. Nervous tissue</h4>
<p>Neurons (cell body, dendrites carry impulses in, axon carries them out) and neuroglia (astrocytes, oligodendrocytes and Schwann cells make myelin, microglia, ependymal cells) that support and protect neurons.</p>

<h3>Cell injury and adaptation</h3>
<p><b>Causes of cell injury:</b> hypoxia and ischaemia (most common), physical agents (trauma, heat, radiation), chemicals and drugs (paracetamol overdose, alcohol), infections, immunological reactions, genetic defects, nutritional imbalance and ageing.</p>
<p><b>Pathogenesis: main targets inside the cell</b></p>
<ul>
<li><b>Cell membrane damage</b>: loss of selective permeability; ions, water and enzymes leak (for example, raised cardiac enzymes after MI).</li>
<li><b>Mitochondrial damage</b>: ATP falls, the Na⁺/K⁺ pump fails, Na⁺ and water enter (swelling); glycolysis rises and lactic acid lowers pH.</li>
<li><b>Ribosome damage</b>: ribosomes detach from rough ER and protein synthesis falls.</li>
<li><b>Nuclear damage</b>: DNA damage leads to apoptosis, or changes in the nucleus such as pyknosis (shrinkage), karyorrhexis (fragmentation) and karyolysis (dissolution) in necrosis.</li>
</ul>
<h4>Adaptive changes</h4>
<table><tr><th>Change</th><th>Meaning</th><th>Example</th></tr>
<tr><td>Atrophy</td><td>Decrease in cell size</td><td>Muscle disuse, ageing brain</td></tr>
<tr><td>Hypertrophy</td><td>Increase in cell size</td><td>Heart muscle in hypertension, bodybuilder's muscles</td></tr>
<tr><td>Hyperplasia</td><td>Increase in cell number</td><td>Endometrium in the menstrual cycle, benign prostatic hyperplasia</td></tr>
<tr><td>Metaplasia</td><td>One adult cell type replaced by another</td><td>Ciliated columnar → squamous epithelium in smokers' bronchi; Barrett's oesophagus</td></tr>
<tr><td>Dysplasia</td><td>Disordered growth, abnormal size and shape (pre-cancerous)</td><td>Cervical dysplasia</td></tr></table>
<p><b>Reversible injury:</b> cell swelling (hydropic change, the earliest sign) and fatty change. <b>Intracellular accumulations:</b> lipids (fatty liver in alcoholism), glycogen (diabetes), proteins, and pigments such as lipofuscin ("wear and tear" pigment), haemosiderin (iron) and melanin.</p>
<h4>Cell death</h4>
<table><tr><th>Feature</th><th>Necrosis</th><th>Apoptosis</th></tr>
<tr><td>Nature</td><td>Always pathological, accidental</td><td>Programmed; physiological or pathological</td></tr>
<tr><td>Cell size</td><td>Swells</td><td>Shrinks</td></tr>
<tr><td>Membrane</td><td>Ruptures, contents leak</td><td>Intact; apoptotic bodies form</td></tr>
<tr><td>Inflammation</td><td>Yes</td><td>No</td></tr>
<tr><td>Types or examples</td><td>Coagulative (MI), liquefactive (brain, abscess), caseous (TB), fat (pancreatitis), gangrene</td><td>Embryonic development, removal of old cells, DNA-damaged cells</td></tr></table>

<h3>Common medical terminology</h3>
<table><tr><th>Part</th><th>Meaning</th><th>Example</th></tr>
<tr><td>-itis</td><td>inflammation</td><td>arthritis, dermatitis</td></tr>
<tr><td>-osis</td><td>abnormal condition</td><td>osteoporosis, necrosis</td></tr>
<tr><td>-aemia / -emia</td><td>condition of the blood</td><td>anaemia, hyperglycaemia</td></tr>
<tr><td>-algia</td><td>pain</td><td>neuralgia, myalgia</td></tr>
<tr><td>-ectomy / -otomy</td><td>surgical removal / cutting</td><td>appendectomy, tracheotomy</td></tr>
<tr><td>-plasia, -trophy</td><td>formation, growth</td><td>hyperplasia, atrophy</td></tr>
<tr><td>tachy- / brady-</td><td>fast / slow</td><td>tachycardia, bradycardia</td></tr>
<tr><td>hyper- / hypo-</td><td>above / below normal</td><td>hypertension, hypoglycaemia</td></tr>
<tr><td>-pnoea, -uria</td><td>breathing, urine</td><td>dyspnoea, polyuria</td></tr></table>
<p>Also know: <b>aetiology</b> (cause), <b>pathogenesis</b> (how disease develops), <b>sign</b> (objective, seen by the examiner) vs <b>symptom</b> (subjective, felt by the patient), <b>acute</b> vs <b>chronic</b>, <b>prognosis</b>.</p>
'''

U2 = '''
<h3>Integumentary system: structure of skin</h3>
<p>Skin is the largest organ (about 2 m², 16% of body weight).</p>
<ul>
<li><b>Epidermis</b> (keratinised stratified squamous, avascular). Layers from deep to surface: stratum basale (dividing cells, melanocytes) → spinosum → granulosum → lucidum (only in thick skin of palms and soles) → corneum (dead keratinised cells). Mnemonic: "Come, Let's Get Sun Burnt" from surface to base.</li>
<li><b>Dermis</b>: papillary layer (loose, with dermal papillae, Meissner's corpuscles) and reticular layer (dense, collagen; hair follicles, sweat and sebaceous glands, Pacinian corpuscles, blood vessels).</li>
<li><b>Hypodermis</b> (subcutaneous layer): adipose and areolar tissue; not part of skin proper.</li>
</ul>
<p><b>Functions:</b> protection (physical, chemical, UV via melanin, microbial), temperature regulation (sweat, blood flow), sensation, vitamin D synthesis, excretion (sweat), absorption (transdermal drugs) and blood reservoir.</p>

<h3>Skin disorders</h3>
<h4>Psoriasis</h4>
<p>Chronic, immune-mediated (T-cell driven, IL-17 and IL-23, TNF-α) inflammatory disease. Keratinocytes multiply so fast that the epidermis turns over in about 3–5 days instead of about 28 days. Result: thick red plaques with silvery scales, usually on the elbows, knees, scalp and lower back. Auspitz sign: pinpoint bleeding when scales are removed. Triggers: stress, infection (streptococcal), drugs (lithium, β-blockers), trauma (Koebner phenomenon). May be linked with psoriatic arthritis.</p>
<h4>Dermatitis (eczema)</h4>
<ul><li><b>Contact dermatitis</b>: irritant (direct damage by soaps, detergents) or allergic (type IV delayed hypersensitivity to nickel, cosmetics, rubber).</li>
<li><b>Atopic dermatitis</b>: genetic barrier defect (filaggrin) plus allergy tendency; itchy, dry, red skin in skin folds; linked with asthma and hay fever.</li></ul>
<p>Features: itching, redness, vesicles, oozing, crusting and, when chronic, thickened skin (lichenification).</p>
<h4>Leprosy (Hansen's disease)</h4>
<p>Chronic infection by <i>Mycobacterium leprae</i>, an acid-fast bacillus that grows best in cooler tissues and invades skin and peripheral nerves (Schwann cells). Spread by respiratory droplets after prolonged contact. The form depends on the patient's cell-mediated immunity:</p>
<table><tr><th>Feature</th><th>Tuberculoid (paucibacillary)</th><th>Lepromatous (multibacillary)</th></tr>
<tr><td>Immunity</td><td>Strong cell-mediated (Th1)</td><td>Weak (Th2)</td></tr>
<tr><td>Lesions</td><td>Few, hypopigmented, anaesthetic patches</td><td>Many nodules, leonine face, loss of eyebrows</td></tr>
<tr><td>Nerves</td><td>Early thickening, local loss of sensation</td><td>Symmetric "glove and stocking" sensory loss</td></tr>
<tr><td>Bacilli</td><td>Few</td><td>Many</td></tr></table>
<p>Nerve damage causes loss of sensation, unnoticed injuries and deformities. Treated with multidrug therapy (rifampicin, dapsone, clofazimine).</p>

<h3>Wound healing</h3>
<ol><li><b>Haemostasis</b> (minutes): vasoconstriction, platelet plug, fibrin clot.</li>
<li><b>Inflammation</b> (1–4 days): neutrophils then macrophages clean the wound.</li>
<li><b>Proliferation</b> (4–21 days): granulation tissue (new capillaries by angiogenesis + fibroblasts), collagen deposition, epithelialisation, wound contraction by myofibroblasts.</li>
<li><b>Remodelling</b> (weeks to a year): collagen type III replaced by type I; scar matures, reaching about 80% of original strength.</li></ol>
<p><b>Primary intention:</b> clean surgical wound with close edges; little granulation tissue, thin scar. <b>Secondary intention:</b> large gaping wound; lots of granulation tissue, contraction and a bigger scar. Healing is delayed by infection, diabetes, poor nutrition (protein, vitamin C, zinc), corticosteroids, poor blood supply and old age.</p>

<h3>Skeletal system</h3>
<p>The adult skeleton has <b>206 bones</b>: axial skeleton 80 and appendicular skeleton 126.</p>
<p><b>Functions:</b> support, protection, movement (levers for muscles), mineral storage (calcium, phosphate), blood cell formation (red marrow) and fat storage (yellow marrow).</p>
<table><tr><th>Type of bone</th><th>Example</th></tr>
<tr><td>Long</td><td>Femur, humerus, phalanges</td></tr>
<tr><td>Short</td><td>Carpals, tarsals</td></tr>
<tr><td>Flat</td><td>Skull bones, sternum, ribs, scapula</td></tr>
<tr><td>Irregular</td><td>Vertebrae, some facial bones</td></tr>
<tr><td>Sesamoid</td><td>Patella (develops inside a tendon)</td></tr></table>
<h4>Axial skeleton (80)</h4>
<ul><li><b>Skull (22):</b> 8 cranial bones (frontal, 2 parietal, 2 temporal, occipital, sphenoid, ethmoid) and 14 facial bones (including mandible, the only movable skull bone, and maxillae).</li>
<li><b>Hyoid (1)</b> and <b>ear ossicles (6)</b>: malleus, incus and stapes on each side.</li>
<li><b>Vertebral column (26 in adults):</b> 7 cervical (C1 atlas, C2 axis), 12 thoracic, 5 lumbar, sacrum (5 fused) and coccyx (4 fused). Curves: cervical and lumbar (convex forward), thoracic and sacral (concave forward).</li>
<li><b>Thoracic cage (25):</b> sternum (manubrium, body, xiphoid process) and 12 pairs of ribs: 7 true (1–7), 3 false (8–10) and 2 floating (11–12).</li></ul>
<h4>Appendicular skeleton (126)</h4>
<ul><li><b>Pectoral girdle:</b> clavicle and scapula (each side).</li>
<li><b>Upper limb (30 each):</b> humerus, radius (thumb side), ulna, 8 carpals, 5 metacarpals, 14 phalanges.</li>
<li><b>Pelvic girdle:</b> two hip bones, each formed from fused ilium, ischium and pubis; the female pelvis is wider with a larger pelvic inlet.</li>
<li><b>Lower limb (30 each):</b> femur (longest, strongest bone), patella, tibia (medial, weight-bearing), fibula, 7 tarsals, 5 metatarsals, 14 phalanges.</li></ul>

<h3>Skeletal muscle and contraction</h3>
<p><b>Organisation:</b> muscle (covered by epimysium) → fascicles (perimysium) → muscle fibres (endomysium) → myofibrils → sarcomeres → myofilaments.</p>
<p><b>Sarcomere</b>, the functional unit, runs from Z line to Z line. A band = length of thick (myosin) filaments, dark; I band = thin (actin) filaments only, light; H zone = thick filaments only; M line = centre. Thin filaments carry tropomyosin and troponin (C, I, T).</p>
{{plate:muscle-contraction}}

<h3>Joints (articulations)</h3>
<table><tr><th>Structural</th><th>Functional</th><th>Example</th></tr>
<tr><td>Fibrous</td><td>Synarthrosis (immovable)</td><td>Sutures of the skull, gomphosis (tooth socket)</td></tr>
<tr><td>Cartilaginous</td><td>Amphiarthrosis (slightly movable)</td><td>Pubic symphysis, intervertebral discs</td></tr>
<tr><td>Synovial</td><td>Diarthrosis (freely movable)</td><td>Knee, shoulder, hip</td></tr></table>
<p><b>Synovial joint features:</b> articular cartilage, joint capsule lined by synovial membrane, synovial fluid, ligaments and sometimes menisci or bursae.</p>
<table><tr><th>Synovial type</th><th>Movement</th><th>Example</th></tr>
<tr><td>Ball and socket</td><td>All directions</td><td>Shoulder, hip</td></tr>
<tr><td>Hinge</td><td>Flexion, extension</td><td>Elbow, knee, interphalangeal</td></tr>
<tr><td>Pivot</td><td>Rotation</td><td>Atlanto-axial, proximal radio-ulnar</td></tr>
<tr><td>Condyloid (ellipsoid)</td><td>Two axes</td><td>Wrist (radiocarpal)</td></tr>
<tr><td>Saddle</td><td>Two axes</td><td>Carpometacarpal joint of the thumb</td></tr>
<tr><td>Plane (gliding)</td><td>Sliding</td><td>Intercarpal, intertarsal</td></tr></table>

<h3>Diseases of bones and joints</h3>
<h4>Rheumatoid arthritis (RA)</h4>
<p>Chronic autoimmune disease of synovial joints, more common in women. T cells and B cells drive the release of TNF-α, IL-1 and IL-6. The synovium thickens into a <b>pannus</b> that erodes cartilage and bone. Features: symmetrical swelling of small joints (hands, wrists), morning stiffness lasting over an hour, deformities (ulnar deviation, swan-neck), fatigue, rheumatoid nodules. Tests: rheumatoid factor, anti-CCP antibodies, raised ESR and CRP.</p>
<h4>Osteoporosis</h4>
<p>Reduced bone mass and deteriorated microarchitecture, so bones become fragile. Bone resorption by osteoclasts exceeds formation by osteoblasts. Risk factors: oestrogen loss after menopause, ageing, low calcium and vitamin D, inactivity, smoking, long-term corticosteroids. Fractures of the hip, vertebrae (loss of height, kyphosis) and wrist. Diagnosis: DEXA scan, T-score of −2.5 or lower.</p>
<h4>Gout</h4>
<p>Hyperuricaemia (raised serum uric acid, the end product of purine metabolism) leads to deposition of <b>monosodium urate crystals</b> in joints. Neutrophils engulf the crystals and release mediators, causing sudden, very painful inflammation, classically of the big toe (podagra). Chronic gout forms tophi and kidney stones. Causes: overproduction (purine-rich food, alcohol, cell breakdown in cancer therapy) or reduced excretion (kidney disease, thiazide diuretics, low-dose aspirin).</p>
'''

U3 = '''
<h3>Body fluids</h3>
<p>Total body water is about 60% of body weight in an adult male (less in females and the elderly, more in infants).</p>
<ul><li><b>Intracellular fluid (ICF):</b> about two-thirds; main ions K⁺, phosphate, proteins.</li>
<li><b>Extracellular fluid (ECF):</b> about one-third; interstitial fluid (about 3/4 of ECF) and plasma (about 1/4); main ions Na⁺, Cl⁻, HCO₃⁻.</li></ul>

<h3>Blood: composition and functions</h3>
<p>Blood is a fluid connective tissue, about 5 litres in an adult, pH 7.35–7.45.</p>
<table><tr><th>Component</th><th>Details</th></tr>
<tr><td>Plasma (about 55%)</td><td>Water about 91%; plasma proteins about 7% (albumin for osmotic pressure and transport, globulins for immunity and transport, fibrinogen for clotting); nutrients, electrolytes, hormones, wastes</td></tr>
<tr><td>RBCs (erythrocytes)</td><td>4.5–5.5 million/µL (male), 4–5 million/µL (female); biconcave, no nucleus, carry O₂ via haemoglobin; life span about 120 days</td></tr>
<tr><td>WBCs (leucocytes)</td><td>4,000–11,000/µL; granulocytes (neutrophils 50–70%, eosinophils 1–4%, basophils 0–1%) and agranulocytes (lymphocytes 20–40%, monocytes 2–8%)</td></tr>
<tr><td>Platelets (thrombocytes)</td><td>1.5–4 lakh/µL; fragments of megakaryocytes; haemostasis; life span 7–10 days</td></tr></table>
<p><b>Functions:</b> transport (O₂, CO₂, nutrients, hormones, wastes), regulation (pH, temperature, osmotic balance) and protection (clotting, immunity).</p>

<h3>Haemopoiesis</h3>
<p>Formation of blood cells, in red bone marrow after birth (flat bones, vertebrae, ends of long bones). A pluripotent haemopoietic stem cell gives rise to a <b>myeloid</b> line (RBCs, platelets, granulocytes, monocytes) and a <b>lymphoid</b> line (lymphocytes).</p>
<p><b>Erythropoiesis:</b> stem cell → proerythroblast → erythroblasts → reticulocyte (loses nucleus) → mature RBC, in about 7 days. Stimulated by <b>erythropoietin</b> from the kidney when tissue O₂ falls. Needs iron, vitamin B12, folic acid, protein, vitamin C and copper.</p>

<h3>Formation of haemoglobin</h3>
<p>Succinyl-CoA + glycine → δ-aminolevulinic acid (ALA synthase, rate-limiting) → porphobilinogen → protoporphyrin IX → + Fe²⁺ (ferrochelatase) → <b>haem</b>. Four haem groups join four globin chains (adult HbA = 2α + 2β). Each Hb molecule carries 4 O₂. Normal Hb: 13–17 g/dL in men, 12–15 g/dL in women.</p>
<p>Old RBCs are destroyed in the spleen: haem → biliverdin → bilirubin (to the liver, conjugated, excreted in bile); iron is recycled; globin is broken into amino acids.</p>

<h3>Mechanism of coagulation</h3>
<p>Haemostasis = vascular spasm → platelet plug → coagulation → clot retraction and fibrinolysis.</p>
<table><tr><th>No.</th><th>Factor</th><th>No.</th><th>Factor</th></tr>
<tr><td>I</td><td>Fibrinogen</td><td>VIII</td><td>Antihaemophilic factor A</td></tr>
<tr><td>II</td><td>Prothrombin</td><td>IX</td><td>Christmas factor</td></tr>
<tr><td>III</td><td>Tissue factor (thromboplastin)</td><td>X</td><td>Stuart–Prower factor</td></tr>
<tr><td>IV</td><td>Calcium</td><td>XI</td><td>Plasma thromboplastin antecedent</td></tr>
<tr><td>V</td><td>Labile factor (proaccelerin)</td><td>XII</td><td>Hageman factor</td></tr>
<tr><td>VII</td><td>Stable factor</td><td>XIII</td><td>Fibrin-stabilising factor</td></tr></table>
<p>There is no factor VI. Tests: PT (extrinsic pathway, monitors warfarin), aPTT (intrinsic pathway, monitors heparin), bleeding time (platelets).</p>
{{plate:coagulation}}

<h3>Blood grouping, Rh factor and transfusion</h3>
<table><tr><th>Group</th><th>Antigen on RBC</th><th>Antibody in plasma</th><th>Can receive from</th></tr>
<tr><td>A</td><td>A</td><td>Anti-B</td><td>A, O</td></tr>
<tr><td>B</td><td>B</td><td>Anti-A</td><td>B, O</td></tr>
<tr><td>AB</td><td>A and B</td><td>None</td><td>All (universal recipient)</td></tr>
<tr><td>O</td><td>None</td><td>Anti-A and anti-B</td><td>O only (universal donor)</td></tr></table>
<p><b>Rh factor:</b> Rh-positive people carry the D antigen (about 93% of Indians). Anti-D forms only after exposure. <b>Erythroblastosis fetalis</b> (haemolytic disease of the newborn): an Rh-negative mother carrying an Rh-positive baby makes anti-D after the first delivery; in the next Rh-positive pregnancy the antibodies cross the placenta and destroy fetal RBCs. Prevented by giving anti-D immunoglobulin to the mother within 72 hours of delivery.</p>
<p><b>Transfusion:</b> grouping and cross-matching must be done first. A mismatch causes agglutination and haemolysis: fever, chills, back pain, haemoglobinuria, kidney failure and shock. Other risks: infection, allergy, volume overload, iron overload with repeated transfusions.</p>

<h3>Lymphatic system</h3>
<ul><li><b>Primary lymphatic organs:</b> red bone marrow (B-cell maturation) and thymus (T-cell maturation).</li>
<li><b>Secondary organs and tissues:</b> lymph nodes (filter lymph), spleen (filters blood, removes old RBCs), tonsils and MALT (Peyer's patches, appendix).</li>
<li><b>Vessels:</b> lymphatic capillaries (blind-ended, very permeable) → lymphatic vessels with valves → lymph nodes → trunks → <b>thoracic duct</b> (drains the left side and both lower limbs) and <b>right lymphatic duct</b> (right upper quarter) → subclavian veins.</li></ul>
<p><b>Lymph formation:</b> about 20 L of fluid filters out of capillaries daily; about 17 L is reabsorbed, and the remaining about 3 L enters lymphatic capillaries as lymph. It moves by skeletal muscle pump, breathing movements and valves.</p>
<p><b>Functions:</b> returns fluid and protein to blood (prevents oedema), absorbs fats from the intestine (lacteals, chyle) and provides immune defence.</p>

<h3>Inflammation and repair</h3>
<div class="def"><b>Definition</b>Inflammation is the protective response of vascularised tissue to injury or infection, aimed at removing the cause and starting repair.</div>
<table><tr><th>Feature</th><th>Acute</th><th>Chronic</th></tr>
<tr><td>Onset and duration</td><td>Fast, minutes; days</td><td>Slow; weeks to years</td></tr>
<tr><td>Main cells</td><td>Neutrophils</td><td>Macrophages, lymphocytes, plasma cells</td></tr>
<tr><td>Tissue changes</td><td>Oedema, exudate</td><td>Tissue destruction, fibrosis, angiogenesis</td></tr>
<tr><td>Example</td><td>Abscess, sore throat</td><td>Tuberculosis, rheumatoid arthritis</td></tr></table>
<p><b>Pathophysiology of acute inflammation:</b> (1) vascular events: brief vasoconstriction, then vasodilation, increased permeability (exudate) and stasis; (2) cellular events: margination, rolling, adhesion, transmigration, chemotaxis and phagocytosis.</p>
{{plate:inflammation}}
<table><tr><th>Mediator</th><th>Source</th><th>Main action</th></tr>
<tr><td>Histamine</td><td>Mast cells, basophils</td><td>Vasodilation, increased permeability</td></tr>
<tr><td>Serotonin</td><td>Platelets</td><td>Increased permeability</td></tr>
<tr><td>Prostaglandins</td><td>Arachidonic acid (COX pathway)</td><td>Vasodilation, pain, fever</td></tr>
<tr><td>Leukotrienes</td><td>Arachidonic acid (lipoxygenase)</td><td>LTB4 chemotaxis; LTC4, D4, E4 bronchoconstriction, permeability</td></tr>
<tr><td>Bradykinin</td><td>Plasma (kinin system)</td><td>Pain, permeability</td></tr>
<tr><td>Complement (C3a, C5a)</td><td>Plasma</td><td>C5a chemotaxis; C3b opsonisation</td></tr>
<tr><td>Cytokines (IL-1, TNF-α, IL-6)</td><td>Macrophages</td><td>Fever, acute-phase proteins, endothelial activation</td></tr>
<tr><td>Nitric oxide, PAF</td><td>Endothelium, leucocytes</td><td>Vasodilation; platelet activation</td></tr></table>
<p><b>Repair:</b> by <b>regeneration</b> (same cell type replaces lost cells, in labile and stable tissues such as epithelium and liver) or by <b>fibrosis</b> (scar tissue, in permanent tissues such as heart muscle and neurons).</p>

<h3>Haematological diseases</h3>
<table><tr><th>Disease</th><th>Cause and mechanism</th><th>Key findings</th></tr>
<tr><td>Iron deficiency anaemia</td><td>Blood loss (menstruation, GI bleeding, hookworm), poor intake, increased need (pregnancy), poor absorption; less haem → less Hb</td><td>Microcytic, hypochromic RBCs; low ferritin; fatigue, pallor, koilonychia (spoon nails), pica</td></tr>
<tr><td>Megaloblastic anaemia</td><td>Vitamin B12 or folic acid deficiency impairs DNA synthesis; nucleus matures slower than cytoplasm. B12 loss: pernicious anaemia (no intrinsic factor), vegan diet, metformin. Folate loss: poor diet, pregnancy, methotrexate, phenytoin</td><td>Macrocytic RBCs, hypersegmented neutrophils; B12 deficiency also causes neuropathy</td></tr>
<tr><td>Sickle cell anaemia</td><td>Autosomal recessive; point mutation in β-globin (glutamic acid → valine at position 6) gives HbS, which polymerises when deoxygenated and sickles RBCs</td><td>Haemolysis, painful vaso-occlusive crises, spleen damage; sickle-cell trait protects against malaria</td></tr>
<tr><td>Thalassaemia</td><td>Inherited reduced synthesis of α or β globin chains; unpaired chains damage RBCs</td><td>Microcytic anaemia; β-thalassaemia major needs regular transfusions, causing iron overload (chelation therapy)</td></tr>
<tr><td>Hereditary and acquired haemolytic anaemias</td><td>Hereditary: spherocytosis (membrane defect), G6PD deficiency (haemolysis with primaquine, sulfonamides, fava beans). Acquired: autoimmune, drugs, infections (malaria), mechanical heart valves</td><td>Raised bilirubin (jaundice), reticulocytes and LDH</td></tr>
<tr><td>Haemophilia</td><td>X-linked recessive (mostly males). A: factor VIII deficiency; B: factor IX deficiency</td><td>Prolonged aPTT, normal PT; bleeding into joints (haemarthrosis) and muscles</td></tr></table>
'''

U4 = '''
<h3>Classification of the peripheral nervous system</h3>
<p>PNS = all nervous tissue outside the brain and spinal cord: 12 pairs of cranial nerves, 31 pairs of spinal nerves, ganglia and sensory receptors.</p>
<ul><li><b>Afferent (sensory) division:</b> carries impulses from receptors to the CNS.</li>
<li><b>Efferent (motor) division:</b> carries impulses from the CNS to effectors.
<ul><li><b>Somatic nervous system:</b> voluntary, to skeletal muscle (ACh on nicotinic receptors).</li>
<li><b>Autonomic nervous system:</b> involuntary, to cardiac muscle, smooth muscle and glands; divided into sympathetic and parasympathetic (and the enteric nervous system of the gut).</li></ul></li></ul>

<h3>Sympathetic vs parasympathetic</h3>
<table><tr><th>Feature</th><th>Sympathetic</th><th>Parasympathetic</th></tr>
<tr><td>Origin</td><td>Thoracolumbar (T1–L2)</td><td>Craniosacral (cranial nerves III, VII, IX, X; S2–S4)</td></tr>
<tr><td>Ganglia</td><td>Near the spinal cord (paravertebral chain, prevertebral)</td><td>Near or in the target organ</td></tr>
<tr><td>Fibres</td><td>Short preganglionic, long postganglionic</td><td>Long preganglionic, short postganglionic</td></tr>
<tr><td>Neurotransmitter at the effector</td><td>Noradrenaline (adrenergic); ACh at sweat glands</td><td>Acetylcholine (cholinergic, muscarinic)</td></tr>
<tr><td>Overall role</td><td>"Fight or flight"</td><td>"Rest and digest"</td></tr></table>
<p>At both ganglia the transmitter is ACh acting on nicotinic receptors. The adrenal medulla acts like a sympathetic ganglion and releases adrenaline into blood.</p>
<table><tr><th>Organ</th><th>Sympathetic effect</th><th>Parasympathetic effect</th></tr>
<tr><td>Eye (pupil)</td><td>Dilates (mydriasis)</td><td>Constricts (miosis); accommodation for near vision</td></tr>
<tr><td>Heart</td><td>Rate and force ↑ (β1)</td><td>Rate ↓ (M2)</td></tr>
<tr><td>Bronchi</td><td>Dilate (β2)</td><td>Constrict, more secretion</td></tr>
<tr><td>Blood vessels</td><td>Mostly constrict (α1)</td><td>Little direct effect</td></tr>
<tr><td>GI tract</td><td>Motility and secretion ↓, sphincters contract</td><td>Motility and secretion ↑, sphincters relax</td></tr>
<tr><td>Urinary bladder</td><td>Detrusor relaxes, sphincter contracts (retention)</td><td>Detrusor contracts (urination)</td></tr>
<tr><td>Salivary glands</td><td>Thick, scanty saliva</td><td>Copious watery saliva</td></tr>
<tr><td>Liver</td><td>Glycogenolysis (glucose ↑)</td><td>Glycogen synthesis</td></tr></table>

<h3>Spinal nerves</h3>
<p><b>31 pairs:</b> 8 cervical, 12 thoracic, 5 lumbar, 5 sacral and 1 coccygeal. Each is a mixed nerve formed by a <b>dorsal (posterior) root</b> carrying sensory fibres (cell bodies in the dorsal root ganglion) and a <b>ventral (anterior) root</b> carrying motor fibres. Branches (rami) of adjacent nerves form plexuses:</p>
<ul><li><b>Cervical plexus</b> (C1–C4): phrenic nerve to the diaphragm (C3–C5).</li>
<li><b>Brachial plexus</b> (C5–T1): upper limb (radial, median, ulnar, musculocutaneous, axillary nerves).</li>
<li><b>Lumbar plexus</b> (L1–L4): femoral and obturator nerves.</li>
<li><b>Sacral plexus</b> (L4–S4): sciatic nerve, the largest nerve in the body.</li>
<li>Thoracic nerves T2–T12 do not form a plexus; they run as intercostal nerves.</li></ul>
<p>A <b>dermatome</b> is the area of skin supplied by one spinal nerve; useful in localising nerve damage and in herpes zoster.</p>

<h3>Cranial nerves</h3>
<table><tr><th>No.</th><th>Name</th><th>Type</th><th>Main function</th></tr>
<tr><td>I</td><td>Olfactory</td><td>Sensory</td><td>Smell</td></tr>
<tr><td>II</td><td>Optic</td><td>Sensory</td><td>Vision</td></tr>
<tr><td>III</td><td>Oculomotor</td><td>Motor</td><td>Most eye movements, pupil constriction, lifting the eyelid</td></tr>
<tr><td>IV</td><td>Trochlear</td><td>Motor</td><td>Superior oblique muscle (eye down and out)</td></tr>
<tr><td>V</td><td>Trigeminal</td><td>Both</td><td>Sensation of the face; muscles of chewing</td></tr>
<tr><td>VI</td><td>Abducens</td><td>Motor</td><td>Lateral rectus (eye abduction)</td></tr>
<tr><td>VII</td><td>Facial</td><td>Both</td><td>Facial expression, taste (anterior 2/3 of the tongue), tears and saliva</td></tr>
<tr><td>VIII</td><td>Vestibulocochlear</td><td>Sensory</td><td>Hearing and balance</td></tr>
<tr><td>IX</td><td>Glossopharyngeal</td><td>Both</td><td>Taste (posterior 1/3), swallowing, parotid gland, carotid sinus reflex</td></tr>
<tr><td>X</td><td>Vagus</td><td>Both</td><td>Parasympathetic supply to heart, lungs and gut; larynx and pharynx</td></tr>
<tr><td>XI</td><td>Accessory</td><td>Motor</td><td>Sternocleidomastoid and trapezius</td></tr>
<tr><td>XII</td><td>Hypoglossal</td><td>Motor</td><td>Tongue movements</td></tr></table>
<div class="tip"><b>Mnemonic for names:</b> "Oh Oh Oh To Touch And Feel Very Good Velvet, Ah Heaven" (I to XII). For type: "Some Say Marry Money But My Brother Says Big Brains Matter More" (S = sensory, M = motor, B = both).</div>

<h3>Special senses</h3>
<h4>Eye</h4>
<ul><li><b>Fibrous layer:</b> sclera (white, protective) and cornea (transparent, main refracting surface).</li>
<li><b>Vascular layer (uvea):</b> choroid (nourishes the retina), ciliary body (ciliary muscle for accommodation; ciliary processes secrete aqueous humour) and iris (controls the pupil).</li>
<li><b>Nervous layer:</b> retina, with rods (dim light, black and white, rhodopsin) and cones (bright light, colour, concentrated in the fovea of the macula). The optic disc (blind spot) has no receptors.</li>
<li><b>Lens</b> (biconvex, changes shape for focusing), <b>aqueous humour</b> (anterior segment; drains through the trabecular meshwork into the canal of Schlemm), <b>vitreous humour</b> (gel in the posterior chamber).</li></ul>
<p><b>Pathway of vision:</b> light → cornea → aqueous humour → pupil → lens → vitreous → retina → optic nerve → optic chiasma → optic tract → lateral geniculate body → visual cortex (occipital lobe).</p>
<table><tr><th>Disorder</th><th>Pathophysiology</th></tr>
<tr><td>Glaucoma</td><td>Raised intraocular pressure (normal 10–21 mmHg) because aqueous humour drains poorly, damaging the optic nerve and narrowing the visual field. Open-angle: chronic, painless, blocked trabecular meshwork. Angle-closure: iris blocks the angle; sudden pain, red eye, an emergency</td></tr>
<tr><td>Cataract</td><td>Opacity of the lens from denatured lens proteins; causes blurred vision and glare. Risk: ageing, diabetes, UV light, smoking, corticosteroids. Treated by surgery with an intraocular lens</td></tr>
<tr><td>Myopia (near-sightedness)</td><td>Eyeball too long or cornea too curved, so distant objects focus in front of the retina. Corrected with a concave (diverging) lens. Hypermetropia is the opposite (convex lens)</td></tr></table>
<h4>Ear</h4>
<ul><li><b>External ear:</b> pinna, external auditory canal (ceruminous glands), tympanic membrane.</li>
<li><b>Middle ear:</b> air-filled cavity with three ossicles (malleus, incus, stapes) that amplify vibrations onto the oval window; the Eustachian tube connects it to the nasopharynx and equalises pressure.</li>
<li><b>Inner ear:</b> cochlea (organ of Corti, hearing) and the vestibular apparatus (utricle, saccule and three semicircular canals, balance).</li></ul>
<table><tr><th>Disorder</th><th>Pathophysiology</th></tr>
<tr><td>Otitis externa</td><td>Infection or inflammation of the external canal ("swimmer's ear"), usually <i>Pseudomonas</i> or <i>Staphylococcus</i>; moisture and scratching damage the skin. Pain on moving the pinna, discharge</td></tr>
<tr><td>Otitis media</td><td>Middle-ear infection, common in children after a cold; the short, horizontal Eustachian tube is blocked, fluid collects and bacteria grow (<i>S. pneumoniae</i>, <i>H. influenzae</i>). Earache, fever, bulging drum, temporary hearing loss</td></tr>
<tr><td>Vertigo</td><td>False sensation of spinning from a vestibular disturbance: BPPV (loose otoconia in a semicircular canal), Ménière's disease (excess endolymph), vestibular neuritis; nausea, imbalance</td></tr></table>
<h4>Nose</h4>
<p>Olfactory epithelium in the roof of the nasal cavity contains olfactory receptor neurons. Odour molecules dissolve in mucus and bind receptors; impulses pass through the cribriform plate to the olfactory bulb and along the olfactory tract (cranial nerve I) to the olfactory cortex. <b>Anosmia</b> is loss of smell, caused by viral upper respiratory infections (including COVID-19), nasal polyps or sinusitis, head injury damaging the olfactory fibres, ageing and neurodegenerative disease.</p>
<h4>Tongue</h4>
<p>Taste buds sit on papillae: fungiform (front), circumvallate (V-shaped row at the back, largest), foliate (sides); filiform papillae have no taste buds and give texture. Five basic tastes: sweet, salty, sour, bitter and umami. Nerves: facial (VII) for the anterior two-thirds, glossopharyngeal (IX) for the posterior third, vagus (X) for the epiglottis region.</p>
'''

U5 = '''
<h3>Anatomy of the heart</h3>
<p>Cone-shaped, about the size of a fist, about 300 g, in the mediastinum with two-thirds left of the midline; apex points down and left (5th intercostal space).</p>
<ul><li><b>Pericardium:</b> fibrous outer layer and serous layer (parietal and visceral), with pericardial fluid between them.</li>
<li><b>Wall:</b> epicardium, myocardium (cardiac muscle), endocardium.</li>
<li><b>Chambers:</b> right and left atria (receiving), right and left ventricles (pumping; the left wall is about three times thicker).</li>
<li><b>Valves:</b> tricuspid (right AV), mitral or bicuspid (left AV), pulmonary and aortic semilunar valves. Chordae tendineae and papillary muscles stop AV valves turning inside out.</li>
<li><b>Coronary circulation:</b> right and left coronary arteries arise from the aorta (the left divides into the anterior descending and circumflex arteries); venous blood drains into the coronary sinus.</li></ul>

<h3>Blood circulation</h3>
<p><b>Pulmonary circulation:</b> right ventricle → pulmonary trunk → pulmonary arteries (deoxygenated blood) → lungs → pulmonary veins (oxygenated) → left atrium.</p>
<p><b>Systemic circulation:</b> left ventricle → aorta → arteries → arterioles → capillaries → venules → veins → superior and inferior vena cava → right atrium.</p>
<p>Special circuits: coronary, hepatic portal (gut → liver), cerebral, fetal.</p>

<h3>Blood vessels</h3>
<table><tr><th>Feature</th><th>Artery</th><th>Vein</th><th>Capillary</th></tr>
<tr><td>Carries</td><td>Blood away from the heart</td><td>Blood to the heart</td><td>Exchange with tissues</td></tr>
<tr><td>Wall</td><td>Thick; tunica media rich in smooth muscle and elastic tissue</td><td>Thin; tunica externa thickest</td><td>Single layer of endothelium</td></tr>
<tr><td>Lumen</td><td>Narrow, round</td><td>Wide, collapses</td><td>Just fits one RBC (about 8 µm)</td></tr>
<tr><td>Valves</td><td>None (except at the heart)</td><td>Present in limbs</td><td>None</td></tr>
<tr><td>Pressure</td><td>High, pulsatile</td><td>Low</td><td>Low</td></tr></table>
<p>Walls have three layers: tunica intima (endothelium), tunica media (smooth muscle) and tunica externa (connective tissue). Arterioles are the main resistance vessels; veins hold about 60–65% of blood volume (capacitance vessels).</p>

<h3>Conduction system and heartbeat</h3>
<p>Cardiac muscle is <b>autorhythmic</b>. Order: SA node (pacemaker, 70–80/min) → atrial muscle → AV node (about 0.1 s delay; can fire 40–60/min on its own) → bundle of His → right and left bundle branches → Purkinje fibres (20–40/min on their own) → ventricular muscle.</p>
{{plate:conduction-ecg}}

<h3>Cardiac output</h3>
<p class="eq">Cardiac output (CO) = stroke volume (SV) × heart rate (HR) ≈ 70 mL × 72/min ≈ 5 L/min</p>
<p>Factors: <b>preload</b> (venous return; Frank–Starling law: greater stretch → stronger contraction), <b>afterload</b> (resistance the ventricle pumps against), <b>contractility</b> (raised by sympathetic stimulation, adrenaline, digoxin) and <b>heart rate</b>. Cardiac index = CO / body surface area.</p>

<h3>Cardiac cycle</h3>
<p>One cycle lasts about 0.8 s at 75 beats/min.</p>
<ol><li><b>Atrial systole</b> (0.1 s): atria contract and top up the ventricles (about 20–30% of filling).</li>
<li><b>Ventricular systole</b> (0.3 s): isovolumetric contraction (all valves closed; AV valves close → first heart sound S1, "lub") then ejection (semilunar valves open).</li>
<li><b>Ventricular diastole</b> (0.5 s): isovolumetric relaxation (semilunar valves close → second heart sound S2, "dub") then rapid and slow filling.</li></ol>
<p>Atrial diastole lasts 0.7 s. End-diastolic volume is about 120–130 mL, end-systolic volume about 50–60 mL; ejection fraction = SV/EDV, normally 55–70%.</p>

<h3>Regulation of blood pressure</h3>
<p class="eq">Blood pressure = cardiac output × total peripheral resistance</p>
<p>Normal adult BP is about 120/80 mmHg. Pulse pressure = systolic − diastolic (about 40). Mean arterial pressure ≈ diastolic + 1/3 pulse pressure (about 93).</p>
<ul><li><b>Short term (seconds) — baroreceptor reflex:</b> stretch receptors in the carotid sinus (via IX) and aortic arch (via X) signal the cardiovascular centre in the medulla. If BP rises: vagal activity increases and sympathetic activity falls, so HR, contractility and vasoconstriction fall. Chemoreceptors and the CNS ischaemic response also help.</li>
<li><b>Long term (hours to days) — hormones and kidney:</b> renin–angiotensin–aldosterone system (low BP → renin → angiotensin II, a vasoconstrictor, + aldosterone → Na⁺ and water retention), ADH (water retention, vasoconstriction), atrial natriuretic peptide (lowers BP by Na⁺ excretion) and renal control of fluid volume.</li></ul>

<h3>Pulse</h3>
<p>The rhythmic expansion of an artery with each heartbeat. Normal adult rate 60–100/min. Sites: radial (most common), carotid, brachial, femoral, popliteal, dorsalis pedis, temporal. Note rate, rhythm, volume and character. Tachycardia above 100/min; bradycardia below 60/min.</p>

<h3>Electrocardiogram (ECG)</h3>
<p>A recording of the heart's electrical activity from electrodes on the skin (standard 12-lead ECG).</p>
<table><tr><th>Part</th><th>Represents</th><th>Normal</th></tr>
<tr><td>P wave</td><td>Atrial depolarisation</td><td>Under 0.12 s</td></tr>
<tr><td>PR interval</td><td>Start of atrial depolarisation to start of ventricular depolarisation (AV delay)</td><td>0.12–0.20 s</td></tr>
<tr><td>QRS complex</td><td>Ventricular depolarisation (hides atrial repolarisation)</td><td>Under 0.12 s</td></tr>
<tr><td>ST segment</td><td>Ventricles fully depolarised</td><td>Isoelectric; elevation suggests MI</td></tr>
<tr><td>T wave</td><td>Ventricular repolarisation</td><td>Upright in most leads</td></tr>
<tr><td>QT interval</td><td>Total ventricular activity</td><td>About 0.35–0.44 s; some drugs prolong it</td></tr></table>

<h3>Pathophysiology of cardiovascular diseases</h3>
<h4>Hypertension</h4>
<p>Persistently raised BP, usually defined as 140/90 mmHg or above (the 2017 American guideline uses 130/80). <b>Primary (essential)</b>, about 90–95%: no single cause; genetics, high salt intake, obesity, stress, alcohol, inactivity, ageing. Mechanisms: overactive sympathetic system and RAAS, kidney Na⁺ retention, endothelial dysfunction and stiff arteries raise cardiac output and/or peripheral resistance. <b>Secondary</b>, about 5–10%: kidney disease, renal artery stenosis, endocrine causes (Conn's syndrome, phaeochromocytoma, Cushing's syndrome, thyroid disease), drugs (oral contraceptives, NSAIDs, steroids) and pregnancy. Often silent; complications include left ventricular hypertrophy, heart failure, stroke, kidney failure and retinopathy.</p>
<h4>Cardiac arrhythmias</h4>
<p>Any abnormality of heart rate, rhythm or conduction. Mechanisms: (1) abnormal impulse formation, such as increased automaticity or triggered activity (after-depolarisations); (2) abnormal conduction, such as heart block or <b>re-entry</b>, where an impulse circles back to re-excite tissue. Causes: ischaemia, electrolyte imbalance (K⁺, Mg²⁺), drugs, thyroid disease, stimulants. Examples: sinus tachycardia and bradycardia, atrial fibrillation (irregularly irregular pulse, risk of stroke from clots), ventricular tachycardia and ventricular fibrillation (cardiac arrest), AV block (first to third degree).</p>
<h4>Congestive heart failure (CHF)</h4>
<p>The heart cannot pump enough blood to meet the body's needs, or does so only at high filling pressure. Causes: ischaemic heart disease, hypertension, valve disease, cardiomyopathy. Compensation (sympathetic activation, RAAS, ventricular remodelling) helps at first but worsens failure over time.</p>
<table><tr><th>Left-sided failure</th><th>Right-sided failure</th></tr>
<tr><td>Blood backs up into the lungs: pulmonary congestion and oedema</td><td>Blood backs up into systemic veins</td></tr>
<tr><td>Breathlessness (dyspnoea), orthopnoea, paroxysmal nocturnal dyspnoea, cough, crackles</td><td>Ankle oedema, raised jugular venous pressure, liver enlargement, ascites</td></tr></table>
<p>Left-sided failure is the most common cause of right-sided failure.</p>
<h4>Ischaemic heart disease (IHD)</h4>
<p>A mismatch between myocardial O₂ supply and demand, almost always because of <b>atherosclerosis of the coronary arteries (coronary artery disease)</b>.</p>
<p><b>Atherosclerosis:</b> endothelial injury → LDL enters and is oxidised → monocytes become macrophages → foam cells → fatty streak → smooth muscle migration and fibrous cap → plaque that narrows the lumen. The plaque may rupture and trigger a thrombus. Risk factors: high LDL, hypertension, smoking, diabetes, obesity, family history, male sex, age. See the <a href="../../pathophysiology/index.html#atherosclerosis">atherosclerosis animation</a>.</p>
<table><tr><th>Type</th><th>Mechanism</th><th>Features</th></tr>
<tr><td>Stable angina</td><td>Fixed narrowing; demand exceeds supply on exertion</td><td>Chest pain on exertion lasting under about 10 minutes, relieved by rest or nitroglycerin</td></tr>
<tr><td>Unstable angina</td><td>Plaque disruption with a partial, non-occlusive thrombus</td><td>Pain at rest or getting worse; medical emergency</td></tr>
<tr><td>Variant (Prinzmetal) angina</td><td>Coronary artery spasm</td><td>Pain at rest, often at night; transient ST elevation</td></tr>
<tr><td>Myocardial infarction</td><td>Plaque rupture → occlusive thrombus → necrosis of heart muscle</td><td>Severe crushing chest pain over 20–30 minutes, sweating, ST elevation (STEMI), raised troponin and CK-MB</td></tr></table>
'''

notes_page('bp104t', 'BP104T', 'Human Anatomy, Physiology and Pathophysiology I',
  'Exam-ready notes for all five units, with step-by-step animations for membrane transport, muscle contraction, blood clotting, inflammation and the heart\'s conduction system.',
  [('Introduction to the human body, cell and tissues; cell injury and adaptation', '12 hours', U1),
   ('Integumentary system; skeletal system, muscles and joints', '12 hours', U2),
   ('Body fluids, blood and lymph; inflammation; blood disorders', '12 hours', U3),
   ('Peripheral nervous system and special senses', '12 hours', U4),
   ('Cardiovascular system', '12 hours', U5)],
  [transport, muscle, coag, inflam, ecg], css, accent='var(--patho)', quiz=Q104, exam=E104)
