# Builds sem1/diagrams/index.html: labelled exam diagrams + mnemonics.
import os
from notes import HEAD, nav2, SITE

def L(x, y, tx, ty, text, anchor='start'):
    """leader line from point (x,y) on the drawing to label at (tx,ty)"""
    return ('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--ink)" stroke-width="1.2"/><circle cx="%d" cy="%d" r="2.5" fill="var(--ink)"/>'
            '<text class="dl" x="%d" y="%d" text-anchor="%s">%s</text>') % (x, y, tx, ty, x, y, tx + (4 if anchor == 'start' else -4), ty + 4, anchor, text)

D = []

# 1 Heart
D.append(('heart', 'Internal structure of the heart (frontal section)', 'BP104T · Unit V', '''
<path d="M180 120 C 120 120, 100 190, 120 250 C 140 310, 230 360, 280 380 C 340 360, 430 310, 450 250 C 470 180, 440 120, 380 120 Z" fill="#f7c9cf" stroke="#b5303f" stroke-width="3"/>
<path d="M280 150 V 370" stroke="#b5303f" stroke-width="10"/>
<path d="M130 215 H 270 M290 215 H 445" stroke="#b5303f" stroke-width="4"/>
<rect x="140" y="130" width="130" height="80" rx="20" fill="#9cc3ee"/><rect x="292" y="130" width="140" height="80" rx="20" fill="#f19aa6"/>
<path d="M145 222 H 270 V 355 C 220 340, 150 300, 145 222 Z" fill="#9cc3ee"/><path d="M292 222 H 440 C 432 300, 340 345, 292 360 Z" fill="#f19aa6"/>
<rect x="160" y="40" width="40" height="95" rx="6" fill="#6f9fd6"/><rect x="160" y="300" width="0" height="0"/>
<path d="M170 380 v-20" stroke="#6f9fd6" stroke-width="0"/>
<path d="M300 120 C 300 60, 360 40, 420 60 L 430 80 C 370 70, 330 90, 330 125 Z" fill="#e05566"/>
<path d="M240 120 C 230 70, 260 50, 300 40 L 305 60 C 280 70, 265 90, 268 125 Z" fill="#7aa6dc"/>
<rect x="436" y="140" width="60" height="18" rx="6" fill="#e07a86"/><rect x="436" y="170" width="60" height="18" rx="6" fill="#e07a86"/>
<g stroke="#fff" stroke-width="5"><line x1="190" y1="215" x2="230" y2="215"/><line x1="320" y1="215" x2="370" y2="215"/></g>
<g stroke="#fff" stroke-width="4"><line x1="262" y1="138" x2="276" y2="128"/><line x1="318" y1="124" x2="330" y2="132"/></g>
''' + L(180, 60, 140, 50, 'Superior vena cava', 'end') + L(200, 170, 120, 160, 'Right atrium', 'end') + L(210, 215, 120, 230, 'Tricuspid valve', 'end') +
 L(200, 290, 120, 300, 'Right ventricle', 'end') + L(280, 340, 200, 385, 'Interventricular septum', 'end') + L(270, 70, 210, 22, 'Pulmonary trunk', 'end') +
 L(400, 55, 520, 40, 'Aorta') + L(490, 150, 520, 120, 'Pulmonary veins') +
 L(380, 170, 520, 200, 'Left atrium') + L(345, 215, 505, 240, 'Mitral valve') +
 L(380, 290, 505, 300, 'Left ventricle') + L(268, 133, 505, 75, 'Semilunar valves'),
 ['Draw the outline first, then the septum, then the four chambers.', 'Colour or shade deoxygenated (right) and oxygenated (left) sides differently.', 'Show the left ventricle wall thicker than the right.', 'Label at least 10 parts; add arrows for the direction of blood flow.']))

# 2 Skin
skin = '''
<rect x="60" y="60" width="380" height="50" fill="#f3d9b8"/>
<rect x="60" y="60" width="380" height="10" fill="#d9b48a"/>
<path d="M60 110 Q85 92 110 110 T160 110 T210 110 T260 110 T310 110 T360 110 T410 110 T440 105 V 230 H 60 Z" fill="#f7c9cf"/>
<rect x="60" y="230" width="380" height="110" fill="#fff0c8"/>
<g fill="#ffe08a" stroke="#d9b13a">''' + ''.join('<circle cx="%d" cy="%d" r="14"/>' % (80 + (k % 9) * 44, 255 + (k // 9) * 30) for k in range(27)) + '''</g>
<path d="M300 30 V 70" stroke="#5a3a1a" stroke-width="5"/><path d="M290 70 h20 l-4 150 h-12 z" fill="#c99a6a"/>
<ellipse cx="320" cy="140" rx="16" ry="10" fill="#f0e08a" stroke="#b5a03a"/>
<path d="M150 60 V 190" stroke="#7aa6dc" stroke-width="3"/><path d="M150 190 q-14 6 0 12 q14 6 0 12 q-14 6 0 12" fill="none" stroke="#7aa6dc" stroke-width="5"/>
<path d="M60 200 C 150 185, 250 215, 440 195" stroke="#d23a4a" stroke-width="4" fill="none"/><path d="M60 212 C 150 200, 250 228, 440 210" stroke="#3f6fd6" stroke-width="4" fill="none"/>
<circle cx="230" cy="132" r="6" fill="#8a4fae"/><ellipse cx="380" cy="215" rx="10" ry="7" fill="#8a4fae"/>
''' + L(70, 64, 470, 52, 'Stratum corneum') + L(90, 88, 470, 78, 'Epidermis') + L(120, 150, 470, 112, 'Dermis') + \
 L(230, 132, 470, 136, "Meissner's corpuscle (touch)") + L(320, 140, 470, 160, 'Sebaceous gland') + L(300, 180, 470, 184, 'Hair follicle') + \
 L(150, 220, 470, 208, 'Sweat gland') + L(380, 215, 470, 232, "Pacinian corpuscle (pressure)") + L(420, 202, 470, 256, 'Blood vessels') + L(260, 300, 470, 300, 'Hypodermis (fat)') + L(300, 40, 470, 30, 'Hair shaft')
D.append(('skin', 'Structure of the skin', 'BP104T · Unit II', skin,
 ['Draw three horizontal bands: epidermis (thin), dermis (wavy upper border), hypodermis (fat cells).', 'Add a hair follicle with sebaceous gland, and a coiled sweat gland opening on the surface.', 'Remember the epidermis layers: "Come, Let\'s Get Sun Burnt" (corneum, lucidum, granulosum, spinosum, basale).']))

# 3 Eye
eye = '''
<circle cx="250" cy="200" r="140" fill="#fff" stroke="#8a8f99" stroke-width="10"/>
<circle cx="250" cy="200" r="132" fill="none" stroke="#7a3a3a" stroke-width="6"/>
<circle cx="250" cy="200" r="126" fill="#f6efe2" stroke="#d98a3a" stroke-width="5"/>
<path d="M118 130 A150 150 0 0 0 118 270" fill="#d6ecfa" stroke="#7fb0d8" stroke-width="5"/>
<path d="M140 150 L 160 165 M140 250 L 160 235" stroke="#3f8f6a" stroke-width="10"/>
<ellipse cx="170" cy="200" rx="18" ry="40" fill="#cfe6f7" stroke="#5a8fd6" stroke-width="2"/>
<path d="M150 150 L 150 175 M150 225 L 150 250" stroke="#8a5a2a" stroke-width="6"/>
<path d="M390 185 h70 v30 h-70" fill="#f2c94c" stroke="#b08a10"/>
<circle cx="376" cy="200" r="5" fill="#d23a4a"/>
<path d="M130 200 L 376 200" stroke="#f08a24" stroke-dasharray="6 6" stroke-width="1.5"/>
''' + L(112, 200, 95, 200, 'Cornea', 'end') + L(126, 236, 20, 345, 'Aqueous humour') + L(150, 165, 95, 110, 'Iris', 'end') + L(172, 230, 95, 250, 'Lens', 'end') + \
 L(156, 240, 95, 290, 'Ciliary body', 'end') + L(250, 70, 330, 30, 'Sclera') + L(260, 78, 470, 70, 'Choroid') + L(290, 84, 470, 100, 'Retina') + \
 L(260, 230, 470, 260, 'Vitreous humour') + L(376, 200, 470, 160, 'Fovea (macula)') + L(430, 214, 470, 230, 'Optic nerve')
D.append(('eye', 'Structure of the eye', 'BP104T · Unit IV', eye,
 ['Draw a large circle with three concentric coats: sclera/cornea, choroid, retina.', 'Place the lens behind the iris and the optic nerve at the back, slightly to the nasal side of the fovea.', 'Label at least 10 parts and show the path of light with a dotted line.']))

# 4 Ear
ear = '''
<path d="M40 120 C 20 160, 30 240, 70 260 L 90 230 C 70 210, 70 170, 90 140 Z" fill="#f3c9a8" stroke="#b5703a" stroke-width="2"/>
<path d="M85 185 H 230" stroke="#c98a5a" stroke-width="26" stroke-linecap="round"/>
<ellipse cx="236" cy="185" rx="6" ry="26" fill="#e9c46a" stroke="#b08a10"/>
<path d="M250 175 l18 -10 l14 12 l16 -4" fill="none" stroke="#7a5a2a" stroke-width="7" stroke-linecap="round"/>
<path d="M250 210 C 270 260, 300 290, 330 320" stroke="#c98a5a" stroke-width="12" fill="none"/>
<g fill="none" stroke="#3f8f6a" stroke-width="6"><path d="M320 140 a24 24 0 1 1 40 6"/><path d="M330 130 a30 30 0 1 1 -6 -40"/><path d="M345 160 a22 22 0 1 0 30 -24"/></g>
<path d="M360 215 a30 30 0 1 0 30 30 a20 20 0 1 0 -20 -20 a10 10 0 1 0 10 10" fill="none" stroke="#8a4fae" stroke-width="7"/>
<path d="M395 200 C 430 190, 460 200, 500 210" stroke="#f2c94c" stroke-width="6" fill="none"/>
''' + L(50, 230, 40, 330, 'Pinna (auricle)') + L(150, 185, 130, 70, 'External auditory canal') + L(236, 165, 260, 40, 'Tympanic membrane') + \
 L(268, 166, 330, 60, 'Ossicles: malleus, incus, stapes') + L(300, 290, 230, 340, 'Eustachian tube', 'end') + L(340, 100, 470, 90, 'Semicircular canals (balance)') + \
 L(380, 250, 470, 290, 'Cochlea (hearing)') + L(470, 205, 470, 170, 'Vestibulocochlear nerve (VIII)')
D.append(('ear', 'Structure of the ear', 'BP104T · Unit IV', ear,
 ['Divide the drawing into external, middle and inner ear with dotted vertical lines.', 'Show the three ossicles in a chain from the eardrum to the oval window.', 'Draw the cochlea as a snail shell and the three semicircular canals at right angles.']))

# 5 Sarcomere
sarc = '''
<line x1="80" y1="110" x2="80" y2="290" stroke="var(--ink)" stroke-width="6"/><line x1="560" y1="110" x2="560" y2="290" stroke="var(--ink)" stroke-width="6"/>
<line x1="320" y1="110" x2="320" y2="290" stroke="var(--mute)" stroke-width="3" stroke-dasharray="6 4"/>
<g fill="#1f5fd6">''' + ''.join('<rect x="80" y="%d" width="190" height="8"/><rect x="370" y="%d" width="190" height="8"/>' % (y, y) for y in (128, 178, 228, 268)) + '''</g>
<g fill="#d7263d">''' + ''.join('<rect x="160" y="%d" width="320" height="14" rx="7"/>' % y for y in (150, 200, 245)) + '''</g>
<g stroke="#d7263d" stroke-width="3">''' + ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x, y, x + (8 if x < 320 else -8), y - 10) for x in range(172, 470, 22) for y in (150, 200, 245)) + '''</g>
<g stroke="var(--ink)" stroke-width="1.5" fill="none"><path d="M160 320 V 330 H 480 V 320"/><path d="M80 80 V 70 H 160 V 80"/><path d="M480 80 V 70 H 560 V 80"/><path d="M270 80 V 70 H 370 V 80"/><path d="M80 350 V 360 H 560 V 350"/></g>
<text class="dl" x="320" y="346" text-anchor="middle">A band (dark; length of thick filaments)</text>
<text class="dl" x="120" y="62" text-anchor="middle">½ I band</text><text class="dl" x="520" y="62" text-anchor="middle">½ I band</text>
<text class="dl" x="320" y="62" text-anchor="middle">H zone</text><text class="dl" x="320" y="384" text-anchor="middle">Sarcomere (Z line to Z line)</text>
<text class="dl" x="80" y="104" text-anchor="middle">Z line</text><text class="dl" x="560" y="104" text-anchor="middle">Z line</text><text class="dl" x="330" y="304">M line</text>
<text class="dl" x="20" y="135" style="fill:#1f5fd6">Actin</text><text class="dl" x="580" y="160" style="fill:#d7263d">Myosin</text>
'''
D.append(('sarcomere', 'Sarcomere (functional unit of skeletal muscle)', 'BP104T · Unit II', sarc,
 ['Draw two Z lines, thin filaments attached to them and thick filaments in the middle.', 'Mark A band, I band, H zone and M line with brackets.', 'In contraction, the I band and H zone shorten; the A band stays the same.']))

# 6 Neuron
neu = '''
<g stroke="#8a4fae" stroke-width="5" fill="none" stroke-linecap="round"><path d="M120 200 L 60 150 L 30 130 M60 150 L 50 110"/><path d="M120 200 L 50 220 L 20 240"/><path d="M120 200 L 80 270 L 70 310"/><path d="M140 180 L 130 110 L 110 80"/></g>
<circle cx="140" cy="200" r="42" fill="#d9c2ee" stroke="#8a4fae" stroke-width="3"/><circle cx="140" cy="200" r="14" fill="#8a4fae"/>
<path d="M180 200 L 540 200" stroke="#8a4fae" stroke-width="5"/>
<g fill="#f2c94c" stroke="#c9a227">''' + ''.join('<rect x="%d" y="188" width="56" height="24" rx="12"/>' % x for x in (210, 280, 350, 420)) + '''</g>
<g stroke="#8a4fae" stroke-width="4" fill="none"><path d="M540 200 L 580 170 M540 200 L 590 200 M540 200 L 580 232"/></g>
<g fill="#8a4fae"><circle cx="584" cy="168" r="7"/><circle cx="596" cy="200" r="7"/><circle cx="584" cy="234" r="7"/></g>
''' + L(60, 150, 40, 60, 'Dendrites') + L(140, 207, 140, 300, 'Nucleus', 'middle') + L(160, 168, 220, 110, 'Cell body (soma)') + \
 L(186, 200, 200, 300, 'Axon hillock') + L(240, 188, 330, 150, 'Myelin sheath (Schwann cell)') + L(273, 200, 330, 290, 'Node of Ranvier') + \
 L(510, 200, 560, 150, 'Axon') + L(590, 226, 610, 340, 'Axon terminals', 'end')
D.append(('neuron', 'Structure of a neuron', 'BP104T · Unit I', neu,
 ['Draw the cell body with nucleus, branched dendrites on one side and a long axon on the other.', 'Show myelin segments with gaps (nodes of Ranvier) and branched axon terminals.', 'Add an arrow showing the direction of the impulse: dendrites → cell body → axon.']))

# 7 Gutzeit
gz = '''
<path d="M180 220 h140 v120 a10 10 0 0 1 -10 10 h-120 a10 10 0 0 1 -10 -10 z" fill="#e8f4fb" stroke="var(--mute)" stroke-width="2"/>
<rect x="184" y="256" width="132" height="90" fill="#d6ebf7"/>
<g fill="#99aaaa"><rect x="200" y="326" width="12" height="9"/><rect x="236" y="330" width="12" height="9"/><rect x="276" y="326" width="12" height="9"/></g>
<rect x="232" y="200" width="36" height="22" fill="#aaa"/>
<rect x="240" y="60" width="20" height="142" fill="#e8f4fb" stroke="var(--mute)" stroke-width="2"/>
<rect x="243" y="120" width="14" height="48" fill="#fff" stroke="#ccc"/>
<rect x="224" y="48" width="52" height="12" fill="var(--mute)"/><rect x="232" y="38" width="36" height="10" fill="#e2b33a" stroke="var(--mute)"/>
''' + L(250, 43, 360, 40, 'Mercuric chloride paper (yellow stain)') + L(250, 52, 360, 70, 'Rubber bung / clamp') + L(250, 144, 360, 140, 'Cotton wool with lead acetate') + \
 L(250, 100, 360, 105, 'Glass tube (about 6.5 mm bore)') + L(250, 210, 360, 210, 'Rubber stopper') + L(300, 290, 360, 270, 'Test solution + stannated HCl, KI, SnCl₂') + L(212, 330, 360, 330, 'Arsenic-free zinc') + L(190, 240, 172, 240, 'Wide-mouthed bottle', 'end')
D.append(('gutzeit-diagram', 'Gutzeit apparatus (limit test for arsenic)', 'BP106T · Unit I', gz,
 ['Draw a wide-mouthed bottle with a stopper and a narrow tube rising from it.', 'Show lead acetate cotton in the tube and mercuric chloride paper clamped at the top.', 'Write the reactions beside it: As⁵⁺ → As³⁺ (KI, SnCl₂); Zn + HCl → [H]; As³⁺ → AsH₃.']))

# 8 Soxhlet
sx = '''
<rect x="250" y="20" width="56" height="100" rx="8" fill="#d9eefb" stroke="var(--mute)" stroke-width="2"/>
<path d="M262 30 q16 9 0 18 q-16 9 0 18 q16 9 0 18 q-16 9 0 18" fill="none" stroke="#5a8fd6" stroke-width="3"/>
<rect x="238" y="124" width="80" height="140" rx="6" fill="#e8f4fb" stroke="var(--mute)" stroke-width="2"/>
<rect x="254" y="146" width="48" height="100" rx="6" fill="#efe6d2" stroke="#b9a37a" stroke-width="2"/>
<path d="M318 252 h18 v-100 h12 v128 h-12" fill="none" stroke="var(--mute)" stroke-width="4"/>
<path d="M238 264 h-26 v-212 h38" fill="none" stroke="var(--mute)" stroke-width="5"/>
<rect x="268" y="264" width="20" height="16" fill="#e8f4fb" stroke="var(--mute)" stroke-width="2"/>
<circle cx="278" cy="322" r="46" fill="#e8f4fb" stroke="var(--mute)" stroke-width="2"/><path d="M236 334 a46 46 0 0 0 84 0 z" fill="#e0c060"/>
<g fill="#f08a24"><path d="M256 386 q6 -16 12 0 z"/><path d="M274 386 q6 -20 12 0 z"/><path d="M292 386 q6 -16 12 0 z"/></g>
''' + L(306, 60, 400, 50, 'Condenser (water in/out)') + L(278, 180, 400, 150, 'Thimble with powdered drug') + L(318, 200, 400, 195, 'Extraction chamber') + \
 L(348, 170, 400, 240, 'Siphon tube') + L(212, 120, 120, 120, 'Vapour tube', 'end') + L(278, 345, 400, 320, 'Round-bottom flask: solvent + extract') + L(280, 380, 400, 370, 'Heat')
D.append(('soxhlet-diagram', 'Soxhlet apparatus (continuous hot extraction)', 'BP105T · Unit IV', sx,
 ['Draw from bottom up: flask → extractor with thimble → condenser.', 'Show the vapour tube on one side and the siphon tube on the other.', 'Use arrows: vapour up, condensate dripping down, siphon back into the flask.']))

MNEM = [
 ('Epidermis layers (surface → deep)', '"Come, Let\'s Get Sun Burnt"', 'Corneum, Lucidum, Granulosum, Spinosum, Basale'),
 ('Cranial nerves (names)', '"Oh Oh Oh To Touch And Feel Very Good Velvet, Ah Heaven"', 'Olfactory, Optic, Oculomotor, Trochlear, Trigeminal, Abducens, Facial, Vestibulocochlear, Glossopharyngeal, Vagus, Accessory, Hypoglossal'),
 ('Cranial nerves (sensory / motor / both)', '"Some Say Marry Money But My Brother Says Big Brains Matter More"', 'S S M M B M B S B B M M for I to XII'),
 ('Carpal bones', '"Some Lovers Try Positions That They Can\'t Handle"', 'Scaphoid, Lunate, Triquetrum, Pisiform, Trapezium, Trapezoid, Capitate, Hamate'),
 ('Tarsal bones', '"Tiger Cubs Need MILC"', 'Talus, Calcaneus, Navicular, Medial / Intermediate / Lateral cuneiforms, Cuboid'),
 ('Vertebrae', '"Breakfast at 7, lunch at 12, dinner at 5"', '7 cervical, 12 thoracic, 5 lumbar'),
 ('Ribs', '"7 – 3 – 2"', '7 true, 3 false, 2 floating pairs'),
 ('Vitamin K-dependent clotting factors', '"1972"', 'Factors X (10), IX (9), VII (7), II (2)'),
 ('Cardinal signs of inflammation', '"Red, Hot, Swollen, Sore, Stiff"', 'Rubor, calor, tumor, dolor, functio laesa'),
 ('Autonomic nervous system', '"Fight or flight" vs "Rest and digest"', 'Sympathetic vs parasympathetic'),
 ('ECG waves', '"P for atria, QRS for ventricles, T to reset"', 'P = atrial depolarisation, QRS = ventricular depolarisation, T = ventricular repolarisation'),
 ('Redox', '"OIL RIG"', 'Oxidation Is Loss, Reduction Is Gain (of electrons)'),
 ('Antacid combination', '"Mg makes you go, Al makes you stop"', 'Magnesium salts are laxative, aluminium salts constipating'),
 ('Buffer equation', '"Salt on top"', 'pH = pKa + log [salt] / [acid]'),
 ('Indicator ranges', '"Methyl Orange is 3–4, Phenolphthalein Pinks at 8–10"', 'Methyl orange 3.1–4.4, phenolphthalein 8.3–10.0'),
 ('Alkaloid tests', '"Don\'t Make Wrong Hypotheses"', "Dragendorff's (orange), Mayer's (cream), Wagner's (brown), Hager's (yellow)"),
 ('Percolation steps', '"Small Interns Pack Many Precious Parcels"', 'Size reduction, Imbibition, Packing, Maceration, Percolation, Pressing'),
 ('Stages of change (TTM)', '"Please Come Prepared, Act Maturely"', 'Precontemplation, Contemplation, Preparation, Action, Maintenance'),
 ('Breaking bad news', 'SPIKES', 'Setting, Perception, Invitation, Knowledge, Emotions, Strategy'),
 ('Clinical notes / handover', 'SOAP · SBAR', 'Subjective, Objective, Assessment, Plan · Situation, Background, Assessment, Recommendation'),
 ('Python slicing', '"Start is in, stop is out"', 'list[1:4] gives items at index 1, 2, 3'),
]

css = ''':root{--accent:#e07a1f}
.dg{border-radius:18px;padding:18px;background:var(--card);border:1px solid color-mix(in srgb,var(--accent) 25%,var(--line));box-shadow:0 10px 30px color-mix(in srgb,var(--accent) 12%,transparent);display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:18px;align-items:start;scroll-margin-top:16px}
.dg h2{grid-column:1/-1;font-size:clamp(22px,2.6vw,28px);color:color-mix(in srgb,var(--accent) 60%,var(--ink))}
.dg h2 small{display:block;font:600 13px "Source Sans 3",sans-serif;color:var(--mute);margin-bottom:4px}
.dg .pic{background:linear-gradient(160deg,var(--tint),#fff 70%);border-radius:14px;border:1px solid var(--line)}
.dg svg{display:block;width:100%;height:auto}
.dl{font:600 13px "Source Sans 3",sans-serif;fill:var(--ink)}
.dg ul{margin:0;padding-inline-start:20px}.dg li{margin:6px 0}
.dg .tipbox{background:var(--tint);border-left:5px solid var(--accent);border-radius:10px;padding:12px 14px}
.dg .tipbox b{display:block;margin-bottom:4px}
@media(max-width:820px){.dg{grid-template-columns:minmax(0,1fr)}.dl{font-size:15px}}
.mn td:nth-child(2){font-weight:700;color:color-mix(in srgb,var(--accent) 65%,var(--ink))}
'''
out = HEAD % ('Exam diagrams and mnemonics', 'Labelled diagrams to draw in exams and memory tricks for B.Pharm Semester 1', '../../', css)
out += nav2(2, 'Semester 1 notes')
out += ('<header class="head"><span class="ccode">Semester 1 · Revision</span><h1>Exam diagrams and mnemonics</h1>'
        '<p>Eight labelled diagrams that are commonly asked to be drawn, with tips on how to draw them quickly, and a table of memory tricks.</p>'
        '<div class="jump">' + ''.join('<a href="#%s">%s</a>' % (d[0], d[1].split(' (')[0]) for d in D) + '<a href="#mnemonics">Mnemonics</a></div></header><main>')
for did, title, where, body, tips in D:
    out += ('<section class="dg" id="%s"><h2><small>%s</small>%s</h2><div class="pic"><svg viewBox="0 0 640 400" role="img" aria-label="%s">%s</svg></div>'
            '<div class="tipbox"><b>How to draw it in the exam</b><ul>%s</ul></div></section>') % (did, where, title, title, body, ''.join('<li>%s</li>' % t for t in tips))
out += ('<section class="unit" id="mnemonics"><h2><small>All subjects</small>Mnemonics and memory tricks</h2><div class="txt"><div class="tw"><table class="mn"><tr><th>Topic</th><th>Trick</th><th>Stands for</th></tr>'
        + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % m for m in MNEM) + '</table></div></div></section>')
out += '</main><footer class="foot">Schematic diagrams for revision. Practise drawing them by hand; label neatly and use a pencil.</footer></body></html>'
d = os.path.join(SITE, 'sem1', 'diagrams'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w').write(out)
print('diagrams written')
