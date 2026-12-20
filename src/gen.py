# Builds the animation pages of the Pharma Study Lab site from scene definitions.
import html, os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV = [('index.html', 'Home'), ('sem1/index.html', 'Semester 1 notes'), ('pharmacology/index.html', 'Pharmacology'),
       ('pathophysiology/index.html', 'Pathophysiology'),
       ('inorganic-chemistry/index.html', 'Inorganic chemistry'),
       ('ip-assays/index.html', 'IP Assays'), ('lab-analyzer/index.html', 'Lab analyzer'), ('search/index.html', 'Search')]


def nav(depth, current):
    pre = '../' * depth
    links = ''.join(
        '<a href="%s%s"%s>%s</a>' % (pre, href, ' aria-current="page"' if label == current else '', label)
        for href, label in NAV[1:])
    return '<nav class="nav"><a class="home" href="%sindex.html">Pharma Study Lab</a>%s</nav>' % (pre, links)


HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%TITLE%%</title>
<meta name="description" content="%%DESC%%">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/site.css">
<style>%%CSS%%</style>
</head>
<body>
'''

PLATE = '''<section class="anim" id="%%ID%%" tabindex="-1" aria-label="%%TITLE%%">
<h2>%%TITLE%%</h2>
<p class="sub">%%SUB%%</p>
<div class="plate">
<div class="stagebox"><div class="stage">%%SVG%%</div>%%LEGEND%%</div>
<div class="side">
<div class="cnt"></div><div class="prog" aria-hidden="true"><i></i></div>
<p class="cap" aria-live="polite"></p>
<div class="ctrl"><button type="button" class="prev">Back</button><button type="button" class="play">Play</button><button type="button" class="next">Next</button></div>
<div class="dots"></div>
<p class="key"><b>Remember for exams</b>%%KEY%%</p>
<details><summary>All steps (revision list)</summary><ol class="steps">%%STEPS%%</ol></details>
</div>
</div>
</section>
'''


def svg(body, label):
    return ('<svg viewBox="0 0 640 360" role="img" aria-label="%s">' % html.escape(label)) + body + '</svg>'


def legend_html(pid):
    from legends import L
    items = L.get(pid)
    if not items: return ''
    return '<div class="legend"><b>Colour key</b>' + ''.join('<span><i style="background:%s"></i>%s</span>' % (c, t) for c, t in items) + '</div>'


def plate_html(p):
    return (PLATE.replace('%%ID%%', p['id']).replace('%%TITLE%%', p['title']).replace('%%SUB%%', p['sub'])
            .replace('%%SVG%%', svg(p['svg'], p['title'])).replace('%%KEY%%', p['key'])
            .replace('%%LEGEND%%', legend_html(p['id']))
            .replace('%%STEPS%%', ''.join('<li>%s</li>' % s for s in p['steps'])))


def page(folder, nav_label, title, intro, plates, css):
    out = HEAD.replace('%%TITLE%%', title).replace('%%DESC%%', html.escape(intro)).replace('%%CSS%%', css)
    out += nav(1, nav_label)
    out += '<header class="head"><h1>%s</h1><p>%s</p><div class="jump">%s</div></header>\n<main>\n' % (
        title, intro, ''.join('<a href="#%s">%s</a>' % (p['id'], p['short']) for p in plates))
    for p in plates:
        out += plate_html(p)
    out += ('</main>\n<footer class="foot">Made by Arpit Sharma, B.Pharmacy, LPU, as a study aid. '
            'Simplified diagrams: check details against your syllabus textbook and pharmacopoeia.</footer>\n'
            '<script src="../assets/anim.js"></script>\n</body>\n</html>\n')
    os.makedirs(os.path.join(SITE, folder), exist_ok=True)
    open(os.path.join(SITE, folder, 'index.html'), 'w').write(out)


# ---------------------------------------------------------------- PHARMACOLOGY
beta = dict(id='propranolol', short='Propranolol (β-blocker)',
    title='Propranolol blocks β1 receptors on the heart',
    sub='Competitive antagonism at a G-protein coupled receptor (Gs → adenylyl cyclase → cAMP).',
    steps=[
        'Adrenaline, released by sympathetic nerves and the adrenal medulla, approaches the β1 receptor on a heart muscle cell. Resting heart rate is about 72 bpm.',
        'Adrenaline binds the β1 receptor, a G-protein coupled receptor, and changes its shape.',
        'The activated receptor switches on the Gs protein. Its αs subunit moves along the membrane to adenylyl cyclase.',
        'Adenylyl cyclase turns ATP into cAMP. cAMP activates protein kinase A, more Ca²⁺ enters, and heart rate and force rise.',
        'Propranolol reaches the same receptor and occupies it without activating it, so adrenaline is pushed off. This is competitive antagonism.',
        'Gs stays off and cAMP falls, so heart rate, force and oxygen demand drop. Uses: hypertension, angina, arrhythmias, migraine prophylaxis.'],
    key='Propranolol is non-selective: it also blocks β2 receptors in the bronchi, so it is avoided in asthma. Cardioselective β1 blockers include atenolol, metoprolol and bisoprolol.',
    svg='''
<rect width="640" height="160" fill="var(--soft)"/>
<rect y="182" width="640" height="178" fill="var(--cell)"/>
<rect y="160" width="640" height="22" fill="var(--mem)"/>
<text class="lbl m" x="16" y="26">Outside the cell</text>
<text class="lbl m" x="16" y="346">Heart muscle cell (cardiac myocyte)</text>
<rect id="b-rec" x="210" y="128" width="40" height="86" rx="14" fill="var(--pharm)" fill-opacity=".22" stroke="var(--pharm)" stroke-width="2"/>
<text class="lbl" x="190" y="234">β1 receptor</text>
<rect x="414" y="132" width="44" height="82" rx="10" fill="#f08a24" fill-opacity=".22" stroke="#f08a24" stroke-width="2"/>
<text class="lbl" x="372" y="122">Adenylyl cyclase</text>
<ellipse cx="226" cy="262" rx="22" ry="13" fill="var(--mute)" fill-opacity=".35"/>
<text class="lbl m" x="214" y="292">Gs</text>
<g transform="translate(262,252)"><g id="b-as"><ellipse rx="18" ry="12" fill="#f08a24"/><text x="-8" y="5" font-size="12" fill="#fff" font-weight="700">αs</text></g></g>
<g class="on3 off4">
<text class="lbl" x="520" y="292">ATP → cAMP ↑</text>
<circle cx="530" cy="308" r="6" fill="#f08a24"/><circle cx="552" cy="314" r="6" fill="#f08a24"/><circle cx="574" cy="306" r="6" fill="#f08a24"/><circle cx="596" cy="314" r="6" fill="#f08a24"/>
<text class="lbl m" x="500" y="340">PKA → Ca²⁺ entry ↑</text>
</g>
<rect x="500" y="200" width="124" height="66" rx="6" fill="var(--card)" stroke="var(--line)"/>
<text class="lbl m" x="512" y="222">Heart rate</text>
<text class="big off3" x="512" y="252">72 bpm</text>
<text class="big on3 off5" x="512" y="252" style="fill:var(--patho)">112 bpm ↑</text>
<text class="big on5" x="512" y="252" style="fill:var(--pharm)">62 bpm ↓</text>
<g transform="translate(70,50)"><g id="b-adr"><circle r="19" fill="var(--patho)"/><text x="-12" y="5" font-size="13" fill="#fff" font-weight="700">Adr</text></g></g>
<g transform="translate(560,46)"><g id="b-pro" class="on4"><polygon points="0,-21 18,-10 18,10 0,21 -18,10 -18,-10" fill="var(--pharm)"/><text x="-14" y="5" font-size="12" fill="#fff" font-weight="700">Prop</text></g></g>
<text class="lbl on4" x="470" y="96" style="fill:var(--pharm)">Propranolol</text>
''')

aspirin = dict(id='aspirin', short='Aspirin (COX)',
    title='Aspirin switches off COX for good',
    sub='Irreversible enzyme inhibition by acetylation of a serine in the cyclo-oxygenase channel.',
    steps=[
        'Phospholipase A2 releases arachidonic acid from membrane phospholipids when tissue is injured or inflamed.',
        'Arachidonic acid slides down the narrow channel of the cyclo-oxygenase (COX) enzyme towards the active site.',
        'COX converts it to prostaglandins: PGE2 causes pain, fever and inflammation and protects the stomach lining; thromboxane A2 makes platelets clump.',
        'Aspirin enters the channel and transfers its acetyl group to serine-530. The acetyl group stays bonded there.',
        'The channel is now blocked. Arachidonic acid cannot reach the active site, so prostaglandin and thromboxane output falls. Salicylate leaves.',
        'The block is irreversible. Platelets have no nucleus and cannot make new COX, so one dose affects them for their whole 7–10 day life. This is why low-dose aspirin is an antiplatelet drug.'],
    key='Aspirin acetylates COX irreversibly; other NSAIDs such as ibuprofen inhibit it reversibly. Loss of protective prostaglandins explains gastric ulcers and bleeding.',
    svg='''
<rect x="16" y="140" width="110" height="80" rx="6" fill="var(--mem)"/>
<text class="lbl" x="26" y="174">Membrane</text><text class="lbl" x="26" y="192">phospholipids</text>
<text class="lbl m" x="20" y="240">Phospholipase A2 ↓</text>
<ellipse cx="320" cy="180" rx="96" ry="76" fill="var(--pharm)" fill-opacity=".16" stroke="var(--pharm)" stroke-width="2"/>
<text class="lbl" x="282" y="120">COX enzyme</text>
<rect x="234" y="170" width="88" height="20" rx="4" fill="var(--bg)"/>
<circle cx="324" cy="180" r="7" fill="var(--pharm)"/>
<text class="lbl m" x="296" y="222">Ser-530</text>
<polygon class="on3" points="316,170 334,170 325,160" fill="#f08a24"/>
<text class="lbl on3" x="336" y="160" style="fill:#c46a10">acetyl</text>
<g transform="translate(150,180)"><g id="a-aa" class="off2"><polyline points="0,0 9,-8 18,0 27,-8 36,0 45,-8 54,0 63,-8 72,0" fill="none" stroke="var(--memd)" stroke-width="5" stroke-linejoin="round"/></g></g>
<text class="lbl off2" x="140" y="160">Arachidonic acid</text>
<g class="on4"><polyline transform="translate(150,180)" points="0,0 9,-8 18,0 27,-8 36,0 45,-8 54,0 63,-8" fill="none" stroke="var(--memd)" stroke-width="5" opacity=".6"/>
<path d="M222 166 l20 20 M242 166 l-20 20" stroke="var(--patho)" stroke-width="4"/></g>
<line class="on2" x1="420" y1="180" x2="448" y2="180" stroke="var(--ink)" stroke-width="2"/>
<g class="on2 off4">
<circle cx="462" cy="150" r="6" fill="var(--patho)"/><text class="lbl" x="474" y="155">PGE₂ → pain, fever,</text><text class="lbl" x="474" y="173">inflammation</text>
<circle cx="462" cy="200" r="6" fill="var(--inorg)"/><text class="lbl" x="474" y="205">PGI₂, PGE₂ → protect</text><text class="lbl" x="474" y="223">stomach lining</text>
<circle cx="462" cy="250" r="6" fill="#f08a24"/><text class="lbl" x="474" y="255">TXA₂ → platelets clump</text>
</g>
<g class="on4"><text class="lbl" x="462" y="170" style="fill:var(--pharm)">Prostaglandins ↓</text><text class="lbl" x="462" y="192" style="fill:var(--pharm)">Thromboxane A₂ ↓</text></g>
<g transform="translate(150,64)"><g id="a-asp" class="on3"><rect width="76" height="28" rx="8" fill="var(--pharm)"/><text x="10" y="19" font-size="13" fill="#fff" font-weight="700">Aspirin</text></g></g>
<text class="lbl on4" x="230" y="316">Salicylate leaves</text>
<g class="on5"><ellipse cx="520" cy="290" rx="30" ry="12" fill="#f3b8c0" stroke="var(--patho)"/><text class="lbl" x="420" y="324">Platelet: no nucleus,</text><text class="lbl" x="420" y="342">no new COX → 7–10 days</text></g>
''')

ppi = dict(id='omeprazole', short='Omeprazole (PPI)',
    title='Omeprazole locks the gastric proton pump',
    sub='A prodrug activated by acid that binds the H⁺/K⁺ ATPase covalently.',
    steps=[
        'Histamine (H2 receptor), acetylcholine (M3) and gastrin (CCK2) stimulate the parietal cell in the stomach lining.',
        'The H⁺/K⁺ ATPase, or proton pump, swaps H⁺ out into the stomach for K⁺. This is the final common step of acid secretion, so gastric pH stays near 1–2.',
        'Omeprazole is absorbed as an inactive prodrug and collects in the acidic space beside the pump.',
        'Acid converts it to an active sulfenamide, which forms a covalent S–S bond with a cysteine on the pump. The pump is locked.',
        'Acid secretion stops until the cell makes new pumps, so one daily dose works for about 24 hours and gastric pH rises above 4. Take it 30–60 minutes before breakfast.'],
    key='PPIs (omeprazole, pantoprazole, esomeprazole) block the final step, so they suppress acid more than H2 blockers such as famotidine. Uses: GERD, peptic ulcer, H. pylori triple therapy.',
    svg='''
<rect width="640" height="110" fill="#f9dfe3"/>
<text class="lbl m" x="16" y="26">Stomach lumen</text>
<text class="lbl off4" x="16" y="48" style="fill:var(--patho)">pH 1–2</text>
<text class="lbl on4" x="16" y="48" style="fill:var(--pharm)">pH above 4</text>
<rect y="110" width="640" height="20" fill="var(--mem)"/>
<rect y="130" width="640" height="230" fill="var(--cell)"/>
<text class="lbl m" x="16" y="346">Parietal cell</text>
<rect id="p-pump" x="296" y="94" width="48" height="52" rx="12" fill="var(--pharm)" fill-opacity=".25" stroke="var(--pharm)" stroke-width="2"/>
<text class="lbl" x="356" y="166">H⁺/K⁺ ATPase</text><text class="lbl m" x="356" y="184">(proton pump)</text>
<g class="on1 off4">
<text class="lbl rise" x="306" y="90" style="fill:var(--patho)">H⁺</text>
<text class="lbl rise d2" x="322" y="90" style="fill:var(--patho)">H⁺</text>
<text class="lbl fall" x="350" y="92" style="fill:var(--inorg)">K⁺</text>
</g>
<g><rect x="96" y="314" width="22" height="18" fill="var(--pharm)"/><text class="lbl" x="84" y="306">H2</text>
<rect x="236" y="314" width="22" height="18" fill="var(--pharm)"/><text class="lbl" x="226" y="306">M3</text>
<rect x="376" y="314" width="22" height="18" fill="var(--pharm)"/><text class="lbl" x="358" y="306">CCK2</text>
<circle class="bob" cx="107" cy="346" r="6" fill="var(--patho)"/><circle class="bob" cx="247" cy="346" r="6" fill="#f08a24"/><circle class="bob" cx="387" cy="346" r="6" fill="var(--inorg)"/></g>
<text class="lbl m" x="440" y="330">histamine · ACh · gastrin</text>
<g transform="translate(30,232)"><g id="p-ome" class="on2"><rect id="p-omer" width="86" height="26" rx="8" fill="var(--mute)"/>
<text class="off3" x="8" y="18" font-size="12" fill="#fff" font-weight="700">Omeprazole</text>
<text class="on3" x="8" y="18" font-size="12" fill="#fff" font-weight="700">Sulfenamide</text></g></g>
<g class="on3"><text class="lbl" x="160" y="40" style="fill:var(--pharm)">S–S bond to cysteine</text>
<rect x="312" y="56" width="16" height="13" rx="2" fill="var(--ink)"/><path d="M315 56 v-5 a5 5 0 0 1 10 0 v5" fill="none" stroke="var(--ink)" stroke-width="2"/></g>
<text class="lbl on4" x="420" y="60" style="fill:var(--pharm)">Acid secretion ↓ for ~24 h</text>
''')

pharm_css = '''
#b-adr,#b-pro,#b-as,#a-aa,#a-asp,#p-ome{transform:none}
.s1 #b-adr{transform:translate(160px,68px)}
.s1 #b-rec{fill-opacity:.5}
.s2 #b-as{transform:translateX(174px)}
.s4 #b-as{transform:none}
.s4 #b-adr{transform:translate(70px,10px);opacity:.4}
.s4 #b-pro{transform:translate(-330px,70px)}
.s1 #a-aa{transform:translateX(86px)}
.s3 #a-asp{transform:translate(84px,102px)}
.s4 #a-asp{transform:translate(80px,206px);opacity:.45}
.s2 #p-ome{transform:translate(160px,-82px)}
.s3 #p-ome{transform:translate(180px,-170px)}
.s3 #p-omer{fill:var(--pharm)}
.s3 #p-pump{fill:var(--mute);stroke:var(--mute)}
.rise{animation:rise 1.6s linear infinite}.d2{animation-delay:.8s}
.fall{animation:fall 1.6s linear infinite}
@keyframes rise{from{transform:translateY(30px);opacity:0}30%{opacity:1}to{transform:translateY(-40px);opacity:0}}
@keyframes fall{from{transform:translateY(-40px);opacity:0}30%{opacity:1}to{transform:translateY(40px);opacity:0}}
'''

page('pharmacology', 'Pharmacology', 'Pharmacology mechanisms',
     'Watch how drugs act at receptors, enzymes and pumps, one step at a time. Press Play, or step with Back and Next (arrow keys work too).',
     [beta, aspirin, ppi], pharm_css)

# ------------------------------------------------------------- PATHOPHYSIOLOGY
hexdef = '<defs><g id="hx"><polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#f2b632" stroke="#b9820f"/></g></defs>'

dm = dict(id='diabetes', short='Type 2 diabetes',
    title='Type 2 diabetes: insulin resistance',
    sub='How insulin moves glucose into muscle and fat cells, and what goes wrong.',
    steps=[
        'After a meal, blood glucose rises and the β-cells of the pancreas release insulin.',
        'Insulin binds the insulin receptor, a tyrosine-kinase receptor, and starts the IRS → PI3K signal inside the cell.',
        'The signal moves GLUT4 transporters from storage vesicles to the membrane, and glucose flows into the cell. Blood glucose returns to normal.',
        'In insulin resistance, linked to obesity and inactivity, the signal is weak. Fewer GLUT4 reach the membrane and glucose builds up in the blood.',
        'β-cells compensate by secreting more insulin (hyperinsulinaemia). Over years they become exhausted and insulin output falls.',
        'Persistent hyperglycaemia follows: fasting glucose ≥ 126 mg/dL or HbA1c ≥ 6.5%. Long term it damages small vessels (eyes, kidneys, nerves) and large ones (heart, brain).'],
    key='Metformin reduces liver glucose output and improves insulin sensitivity; it is first-line in type 2 diabetes. Type 1 is different: autoimmune β-cell destruction, so insulin is absent.',
    svg=hexdef + '''
<rect width="640" height="150" fill="var(--blood)"/>
<text class="lbl m" x="16" y="26">Blood</text>
<rect y="150" width="640" height="22" fill="var(--mem)"/>
<rect y="172" width="640" height="188" fill="var(--cell)"/>
<text class="lbl m" x="16" y="346">Muscle or fat cell</text>
<rect x="164" y="124" width="10" height="64" rx="4" fill="var(--patho)"/><rect x="188" y="124" width="10" height="64" rx="4" fill="var(--patho)"/>
<text class="lbl" x="130" y="212">Insulin receptor</text>
<text class="lbl on3" x="130" y="230" style="fill:var(--patho)">signal weak (resistance)</text>
<path class="on1" d="M181 240 C 220 280, 260 290, 300 288" fill="none" stroke="var(--pharm)" stroke-width="2" stroke-dasharray="5 4"/>
<text class="lbl on1" x="200" y="318" style="fill:var(--pharm)">IRS → PI3K</text>
<g transform="translate(330,282)"><g id="d-ga"><circle r="17" fill="var(--card)" stroke="var(--inorg)" stroke-width="3"/><rect x="-4" y="-10" width="8" height="20" fill="var(--inorg)"/></g></g>
<g transform="translate(430,292)"><g id="d-gb"><circle r="17" fill="var(--card)" stroke="var(--inorg)" stroke-width="3"/><rect x="-4" y="-10" width="8" height="20" fill="var(--inorg)"/></g></g>
<text class="lbl" x="470" y="330">GLUT4</text>
<g id="d-g1"><use href="#hx" x="330" y="96"/></g>
<g id="d-g2"><use href="#hx" x="430" y="80"/></g>
<g id="d-g3"><use href="#hx" x="330" y="56"/></g>
<use href="#hx" x="250" y="60"/><use href="#hx" x="520" y="110"/>
<g class="on3"><use href="#hx" x="280" y="100"/><use href="#hx" x="380" y="40"/><use href="#hx" x="470" y="124"/><use href="#hx" x="560" y="60"/><use href="#hx" x="400" y="110"/><use href="#hx" x="230" y="120"/></g>
<text class="lbl" x="250" y="26">glucose</text>
<g transform="translate(70,60)"><g id="d-ins"><circle r="14" fill="var(--pharm)"/><text x="-10" y="4" font-size="11" fill="#fff" font-weight="700">Ins</text></g></g>
<rect x="560" y="12" width="70" height="30" rx="15" fill="var(--card)" stroke="var(--line)"/><text class="lbl" x="572" y="32">β-cells</text>
<g class="on4"><circle cx="110" cy="40" r="10" fill="var(--pharm)"/><circle cx="140" cy="90" r="10" fill="var(--pharm)"/><circle cx="600" cy="100" r="10" fill="var(--pharm)"/><circle cx="200" cy="30" r="10" fill="var(--pharm)"/>
<text class="lbl" x="420" y="140" style="fill:var(--pharm)">insulin ↑ (compensation)</text></g>
<g class="on5"><rect x="476" y="190" width="150" height="60" rx="6" fill="var(--card)" stroke="var(--patho)"/>
<text class="lbl" x="488" y="214" style="fill:var(--patho)">FBS ≥ 126 mg/dL</text><text class="lbl" x="488" y="236" style="fill:var(--patho)">HbA1c ≥ 6.5%</text></g>
''')

asthma = dict(id='asthma', short='Asthma',
    title='Asthma: why the airway narrows',
    sub='Cross-section of a bronchiole during an allergic asthma attack, then treatment.',
    steps=[
        'A normal bronchiole: relaxed smooth muscle (red ring), thin mucosa (pink) and a wide airway (white).',
        'An allergen such as house-dust mite or pollen is inhaled. In a sensitised person it binds IgE already sitting on mast cells.',
        'Mast cells degranulate and release histamine, leukotrienes (LTC4, LTD4) and prostaglandins.',
        'Early phase, within minutes: smooth muscle contracts and the airway narrows (bronchospasm).',
        'Late phase, 4–8 hours: eosinophils arrive, the mucosa swells and mucus plugs form. Wheeze, breathlessness and a falling FEV1 follow.',
        'Treatment: salbutamol (β2 agonist) relaxes the muscle within minutes, inhaled corticosteroids calm the inflammation, and montelukast blocks leukotriene receptors.'],
    key='Asthma is reversible airway obstruction: FEV1 improves by more than 12% after a bronchodilator. COPD is mostly irreversible. Non-selective β-blockers can trigger bronchospasm.',
    svg='''
<circle cx="200" cy="182" r="140" fill="var(--blood)" stroke="var(--line)"/>
<circle id="as-muc" cx="200" cy="182" r="104" fill="var(--mucosa)"/>
<circle id="as-mus" cx="200" cy="182" r="112" fill="none" stroke="var(--patho)" stroke-width="7"/>
<circle id="as-lum" cx="200" cy="182" r="86" fill="var(--card)"/>
<text class="lbl m off3" x="160" y="187">Airway lumen</text>
<g class="on4 off5"><ellipse cx="170" cy="168" rx="12" ry="8" fill="#d8cf7a"/><ellipse cx="226" cy="196" rx="10" ry="7" fill="#d8cf7a"/><ellipse cx="200" cy="160" rx="7" ry="5" fill="#d8cf7a"/>
<circle cx="110" cy="110" r="5" fill="#e07a2e"/><circle cx="300" cy="140" r="5" fill="#e07a2e"/><circle cx="270" cy="270" r="5" fill="#e07a2e"/><circle cx="120" cy="250" r="5" fill="#e07a2e"/></g>
<text class="lbl m" x="16" y="350">Red ring: smooth muscle · pink: mucosa · white: airway</text>
<circle cx="520" cy="132" r="46" fill="var(--card)" stroke="var(--patho)" stroke-width="2"/>
<g class="off2"><circle cx="505" cy="120" r="6" fill="var(--patho)"/><circle cx="530" cy="115" r="6" fill="var(--patho)"/><circle cx="515" cy="142" r="6" fill="var(--patho)"/><circle cx="540" cy="140" r="6" fill="var(--patho)"/><circle cx="500" cy="148" r="6" fill="var(--patho)"/></g>
<path d="M500 88 v-8 l-6 -7 M500 80 l6 -7 M540 88 v-8 l-6 -7 M540 80 l6 -7" stroke="var(--pharm)" stroke-width="2" fill="none"/>
<text class="lbl" x="474" y="198">Mast cell (IgE)</text>
<g transform="translate(624,24)"><g id="as-alg" class="on1"><polygon points="0,-12 4,-4 12,0 4,4 0,12 -4,4 -12,0 -4,-4" fill="var(--inorg)"/></g></g>
<text class="lbl on1 off3" x="560" y="56" style="fill:var(--inorg)">allergen</text>
<g class="on2"><circle cx="452" cy="104" r="5" fill="var(--patho)"/><circle cx="460" cy="160" r="5" fill="var(--patho)"/><circle cx="586" cy="110" r="5" fill="var(--patho)"/><circle cx="590" cy="168" r="5" fill="var(--patho)"/>
<line x1="440" y1="182" x2="362" y2="182" stroke="var(--patho)" stroke-width="2"/><path d="M362 182 l10 -6 v12 z" fill="var(--patho)"/>
<text class="lbl" x="420" y="226">histamine · leukotrienes</text><text class="lbl" x="420" y="244">prostaglandins</text></g>
<g class="on5"><text class="lbl" x="380" y="290" style="fill:var(--pharm)">Salbutamol → muscle relaxes</text>
<text class="lbl" x="380" y="310" style="fill:var(--pharm)">Inhaled steroid → inflammation ↓</text>
<text class="lbl" x="380" y="330" style="fill:var(--pharm)">Montelukast → leukotrienes blocked</text></g>
''')

athero = dict(id='atherosclerosis', short='Atherosclerosis',
    title='Atherosclerosis: from LDL to heart attack',
    sub='A length-wise slice of an artery as a plaque forms and ruptures.',
    steps=[
        'A healthy artery: smooth endothelium and blood flowing freely.',
        'The endothelium is damaged by high blood pressure, smoking or high glucose, and LDL cholesterol slips into the vessel wall.',
        'Trapped LDL is oxidised. Monocytes are attracted into the wall and become macrophages.',
        'Macrophages swallow oxidised LDL and turn into foam cells. Groups of foam cells form a fatty streak.',
        'Smooth muscle cells migrate in and build a fibrous cap. The plaque bulges into the lumen and narrows it, causing angina on exertion.',
        'If the cap ruptures, platelets stick and a clot (thrombus) forms on top. It can block the artery: myocardial infarction in the heart, stroke in the brain.'],
    key='Statins lower LDL and stabilise plaques; low-dose aspirin stops platelets clumping on a ruptured plaque. Risk factors: high LDL, hypertension, smoking, diabetes.',
    svg='''
<rect y="20" width="640" height="56" fill="var(--blood)" stroke="var(--line)"/>
<rect y="262" width="640" height="62" fill="var(--blood)" stroke="var(--line)"/>
<rect y="76" width="640" height="186" fill="#fbe6e6"/>
<line x1="0" y1="76" x2="640" y2="76" stroke="var(--patho)" stroke-width="2"/>
<line x1="0" y1="262" x2="640" y2="262" stroke="var(--patho)" stroke-width="2"/>
<text class="lbl m" x="16" y="14">Artery wall</text>
<text class="lbl m" x="16" y="346">Artery wall (intima below the red endothelium line)</text>
<g id="at-rbc"><g class="flow"><ellipse cx="80" cy="130" rx="14" ry="7" fill="#d23a4a"/><ellipse cx="200" cy="200" rx="14" ry="7" fill="#d23a4a"/><ellipse cx="330" cy="120" rx="14" ry="7" fill="#d23a4a"/><ellipse cx="460" cy="180" rx="14" ry="7" fill="#d23a4a"/><ellipse cx="580" cy="130" rx="14" ry="7" fill="#d23a4a"/><ellipse cx="560" cy="226" rx="14" ry="7" fill="#d23a4a"/></g></g>
<text class="lbl m off1" x="40" y="246">blood flow →</text>
<g class="on1"><line x1="270" y1="262" x2="290" y2="262" stroke="#fbe6e6" stroke-width="4"/><line x1="330" y1="262" x2="350" y2="262" stroke="#fbe6e6" stroke-width="4"/></g>
<g transform="translate(260,216)"><g id="at-l1"><circle class="at-ldl" r="9" fill="#f2b632"/></g></g>
<g transform="translate(310,206)"><g id="at-l2"><circle class="at-ldl" r="9" fill="#f2b632"/></g></g>
<g transform="translate(356,222)"><g id="at-l3"><circle class="at-ldl" r="9" fill="#f2b632"/></g></g>
<text class="lbl on1 off3" x="200" y="300">LDL →</text>
<g transform="translate(470,160)"><g id="at-mono" class="on2"><circle r="13" fill="var(--pharm)"/><circle r="5" fill="#fff" opacity=".6"/></g></g>
<text class="lbl on2 off3" x="400" y="300">monocyte → macrophage</text>
<g class="on3"><circle cx="290" cy="292" r="14" fill="#f5d98a" stroke="#c9a24a"/><circle cx="286" cy="288" r="3" fill="#fff"/><circle cx="294" cy="296" r="3" fill="#fff"/>
<circle cx="330" cy="296" r="14" fill="#f5d98a" stroke="#c9a24a"/><circle cx="326" cy="292" r="3" fill="#fff"/><circle cx="334" cy="300" r="3" fill="#fff"/></g>
<text class="lbl on3 off4" x="380" y="296">foam cells → fatty streak</text>
<path id="at-plq" class="on4" d="M200 262 Q310 130 420 262 Z" fill="#f5d98a" stroke="#d9a441" stroke-width="5"/>
<text class="lbl on4 off5" x="430" y="200">plaque narrows lumen</text>
<g class="on5"><path d="M268 205 Q312 92 362 205 Z" fill="#8e1b2b"/><circle cx="300" cy="170" r="4" fill="#f3b8c0"/><circle cx="320" cy="150" r="4" fill="#f3b8c0"/><circle cx="335" cy="178" r="4" fill="#f3b8c0"/>
<text class="lbl" x="400" y="120" style="fill:var(--patho)">cap ruptures → thrombus</text><text class="lbl" x="400" y="140" style="fill:var(--patho)">→ MI or stroke</text></g>
''')

patho_css = ''':root{--accent:var(--patho)}
:root{--mucosa:light-dark(#f6cfd4,#4a2a30)}
#d-ins,#d-ga,#d-gb,#d-g1,#d-g2,#d-g3,#as-alg,#at-l1,#at-l2,#at-l3,#at-mono{transform:none}
.s1 #d-ins{transform:translate(111px,62px)}
.s2 #d-ga{transform:translateY(-121px)}
.s2 #d-gb{transform:translateY(-131px)}
.s3 #d-gb{transform:none}
.s2 #d-g1{transform:translateY(140px)}
.s2 #d-g2{transform:translateY(170px)}
.s2 #d-g3{transform:translateY(150px)}
#as-lum,#as-muc,#at-plq{transform-box:fill-box;transform-origin:center}
.s3 #as-lum{transform:scale(.6)}
.s3 #as-mus{stroke-width:17}
.s4 #as-lum{transform:scale(.36)}
.s5 #as-lum{transform:scale(.95)}
.s5 #as-mus{stroke-width:7}
.s1 #as-alg{transform:translate(-104px,64px)}
.s1 #at-l1{transform:translateY(64px)}
.s1 #at-l2{transform:translateY(78px)}
.s1 #at-l3{transform:translateY(66px)}
.s2 .at-ldl{fill:#9b6a2f}
.s2 #at-mono{transform:translate(-160px,140px)}
.s3 #at-mono{opacity:0}
#at-plq{transform-origin:center bottom;transform:scaleY(.1)}
.s4 #at-plq{transform:scaleY(1)}
.s5 #at-rbc{opacity:.35}
'''

page('pathophysiology', 'Pathophysiology', 'Pathophysiology in motion',
     'See how common diseases develop inside cells and tissues, and where drugs step in. Press Play, or step with Back and Next.',
     [dm, asthma, athero], patho_css)

# --------------------------------------------------------- INORGANIC CHEMISTRY
def cylinders(prefix, liq_t, liq_s):
    out = ''
    for x, cls, label in ((70, 't', 'Test'), (210, 'st', 'Standard')):
        out += ('<rect x="%d" y="40" width="70" height="282" rx="6" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>' % x)
        out += ('<g class="%s-lq"><rect class="%s-liq %s" x="%d" y="82" width="62" height="236" fill="%s"/>'
                '<rect class="%s-op %s" x="%d" y="82" width="62" height="236" fill="#ffffff" opacity="0"/></g>'
                % (prefix, prefix, cls, x + 4, liq_t if cls == 't' else liq_s, prefix, cls, x + 4))
        out += '<line x1="%d" y1="82" x2="%d" y2="82" stroke="var(--mute)" stroke-dasharray="4 3"/>' % (x - 6, x + 76)
        out += '<text class="lbl" x="%d" y="344">%s</text>' % (x + 4, label)
    out += '<text class="lbl m" x="286" y="86">50 mL</text>'
    return out


def drops(cls, text):
    return ('<g class="%s"><path d="M105 6 v20 M245 6 v20" stroke="var(--ink)" stroke-width="2"/>'
            '<path d="M101 22 l4 8 l4 -8 M241 22 l4 8 l4 -8" fill="var(--ink)"/>'
            '<circle class="drip" cx="105" cy="34" r="4" fill="var(--inorg)"/><circle class="drip" cx="245" cy="34" r="4" fill="var(--inorg)"/>'
            '<text class="lbl" x="330" y="30" style="fill:var(--inorg)">%s</text></g>' % (cls, text))


chloride = dict(id='chloride', short='Limit test: chloride',
    title='Limit test for chloride (IP)',
    sub='Compare the opalescence of silver chloride from the sample with a standard.',
    steps=[
        'Test: dissolve the specified amount of sample in water in a Nessler cylinder. Standard: take the prescribed volume of standard chloride solution (25 ppm Cl⁻) in a second cylinder.',
        'Add 10 mL of dilute nitric acid to each. The acid medium stops other ions such as carbonate from precipitating silver as Ag₂CO₃ or Ag₂O.',
        'Dilute both to 50 mL with water and stir.',
        'Add 1 mL of 0.1 M silver nitrate to each. Chloride gives insoluble silver chloride: Ag⁺ + Cl⁻ → AgCl↓, seen as white opalescence.',
        'Stand for 5 minutes away from light (AgCl darkens in light). View down the cylinders against a black background: if the test is no more opalescent than the standard, the sample passes.'],
    key='Limit tests are semi-quantitative: they check that an impurity is below a set limit, not its exact amount. Nitric acid is used because HCl would add chloride and H₂SO₄ would add sulphate.',
    svg='<rect class="on4" x="40" y="30" width="270" height="300" rx="8" fill="#111"/>' + cylinders('cl', '#d6ebf7', '#d6ebf7') +
        drops('on1 off2', '+ 10 mL dilute HNO₃') + drops('on3 off4', '+ 1 mL 0.1 M AgNO₃') + '''
<g class="off1"><text class="lbl" x="330" y="120">Test: sample in water</text><text class="lbl" x="330" y="142">Standard: chloride standard</text><text class="lbl m" x="330" y="164">(25 ppm Cl⁻)</text></g>
<g class="on1 off3"><text class="lbl" x="330" y="120">Acid medium:</text><text class="lbl m" x="330" y="142">no Ag₂CO₃ or Ag₂O precipitate</text></g>
<g class="on3"><text class="big" x="330" y="200">Ag⁺ + Cl⁻ → AgCl↓</text><text class="lbl m" x="330" y="224">white opalescence</text></g>
<g class="on4"><text class="lbl" x="330" y="268">5 min, protected from light</text><text class="lbl" x="330" y="296" style="fill:var(--inorg)">Test ≤ Standard → passes</text></g>
''')

antacid = dict(id='antacid', short='Antacids',
    title='Antacids neutralise gastric acid',
    sub='Universal-indicator colour and a pH dial as different antacids react with HCl.',
    steps=[
        'Gastric juice is mostly hydrochloric acid, pH about 1.5. In hyperacidity it causes heartburn and dyspepsia.',
        'Magnesium hydroxide reacts quickly: Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O. Side effect: it is laxative.',
        'Aluminium hydroxide reacts more slowly: Al(OH)₃ + 3HCl → AlCl₃ + 3H₂O. Side effect: it is constipating, so the two are combined to balance each other.',
        'The pH rises to about 3.5–4. Pepsin is much less active and symptoms ease; the stomach is not made fully neutral.',
        'Sodium bicarbonate acts fastest but releases gas: NaHCO₃ + HCl → NaCl + H₂O + CO₂↑. It is absorbed and can cause systemic alkalosis; calcium carbonate can cause acid rebound.'],
    key='An ideal antacid is non-systemic (not absorbed), fast and long-acting, and does not release CO₂. Mg/Al hydroxide combinations come closest; add simethicone for gas.',
    svg='''
<path d="M60 70 h200 l-14 250 a10 10 0 0 1 -10 10 h-152 a10 10 0 0 1 -10 -10 z" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<path id="an-liq" d="M70 140 h180 l-10 176 a6 6 0 0 1 -6 6 h-148 a6 6 0 0 1 -6 -6 z" fill="#e9455a"/>
<text class="lbl" x="104" y="350">Stomach acid (HCl)</text>
<g class="on1 off2"><circle class="bob" cx="120" cy="110" r="5" fill="#fff" stroke="var(--mute)"/><circle class="bob" cx="150" cy="100" r="5" fill="#fff" stroke="var(--mute)"/><circle class="bob" cx="180" cy="114" r="5" fill="#fff" stroke="var(--mute)"/><text class="lbl" x="96" y="60">+ Mg(OH)₂</text></g>
<g class="on2 off3"><ellipse class="bob" cx="160" cy="108" rx="30" ry="9" fill="#eef" stroke="var(--mute)"/><text class="lbl" x="96" y="60">+ Al(OH)₃ gel</text></g>
<g class="on4"><circle class="up" cx="120" cy="300" r="6" fill="none" stroke="#fff" stroke-width="2"/><circle class="up u2" cx="160" cy="300" r="5" fill="none" stroke="#fff" stroke-width="2"/><circle class="up u3" cx="200" cy="300" r="7" fill="none" stroke="#fff" stroke-width="2"/><text class="lbl" x="96" y="60">+ NaHCO₃ → CO₂ gas</text></g>
<path d="M310 220 A90 90 0 0 1 336.4 156.4" stroke="#e9455a" stroke-width="16" fill="none"/>
<path d="M336.4 156.4 A90 90 0 0 1 400 130" stroke="#f2b632" stroke-width="16" fill="none"/>
<path d="M400 130 A90 90 0 0 1 463.6 156.4" stroke="#3aa65a" stroke-width="16" fill="none"/>
<path d="M463.6 156.4 A90 90 0 0 1 490 220" stroke="#3f63d6" stroke-width="16" fill="none"/>
<text class="lbl m" x="300" y="242">0</text><text class="lbl m" x="394" y="116">7</text><text class="lbl m" x="482" y="242">14</text>
<line id="an-ndl" x1="400" y1="220" x2="400" y2="146" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>
<circle cx="400" cy="220" r="8" fill="var(--ink)"/>
<text class="big off1" x="360" y="268">pH ≈ 1.5</text>
<text class="big on1 off2" x="360" y="268">pH ≈ 2.5</text>
<text class="big on2" x="352" y="268">pH ≈ 3.5–4</text>
<text class="lbl m off1" x="300" y="310">HCl, pH about 1.5</text>
<text class="lbl on1 off2" x="300" y="310">Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O</text>
<text class="lbl on2 off4" x="300" y="310">Al(OH)₃ + 3HCl → AlCl₃ + 3H₂O</text>
<text class="lbl on4" x="300" y="310">NaHCO₃ + HCl → NaCl + H₂O + CO₂↑</text>
<text class="lbl m on1 off2" x="300" y="332">fast · laxative</text>
<text class="lbl m on2 off3" x="300" y="332">slow · constipating</text>
<text class="lbl m on3 off4" x="300" y="332">pepsin activity falls above pH 4</text>
<text class="lbl m on4" x="300" y="332">fast · systemic · gas, alkalosis</text>
''')

iron = dict(id='iron', short='Limit test: iron',
    title='Limit test for iron (IP)',
    sub='Iron forms a purple ferrous thioglycollate complex in alkaline citrate solution.',
    steps=[
        'Test: dissolve the specified amount of sample in water in a Nessler cylinder. Standard: take the prescribed volume of standard iron solution in a second cylinder.',
        'Add 2 mL of 20% w/v iron-free citric acid to each. Citrate complexes the iron so it does not precipitate as ferric hydroxide when the solution is made alkaline.',
        'Add 0.1 mL of thioglycollic acid. It reduces Fe³⁺ to Fe²⁺.',
        'Make alkaline with iron-free ammonia solution, dilute to 50 mL with water, and stand for 5 minutes.',
        'A purple colour of ferrous thioglycollate develops. If the test is no deeper in colour than the standard, the sample passes.'],
    key='The purple complex forms only in alkaline medium, which is why ammonia is added. Reagents must be iron-free, or the result will be falsely high.',
    svg=cylinders('fe', '#d6ebf7', '#d6ebf7') + drops('on1 off2', '+ 2 mL 20% citric acid') + drops('on2 off3', '+ 0.1 mL thioglycollic acid') +
        drops('on3 off4', '+ iron-free ammonia, to 50 mL') + '''
<g class="off1"><text class="lbl" x="330" y="120">Test: sample in water</text><text class="lbl" x="330" y="142">Standard: iron standard solution</text></g>
<g class="on1 off2"><text class="lbl" x="330" y="120">Citric acid: keeps iron in solution</text><text class="lbl m" x="330" y="142">no Fe(OH)₃ in alkali</text></g>
<g class="on2"><text class="big" x="330" y="200">Fe³⁺ → Fe²⁺</text><text class="lbl m" x="330" y="224">reduced by thioglycollic acid</text></g>
<g class="on3 off4"><text class="lbl" x="330" y="268">alkaline, 50 mL, stand 5 min</text></g>
<g class="on4"><text class="lbl" x="330" y="268" style="fill:#8a4fae">purple ferrous thioglycollate</text><text class="lbl" x="330" y="294" style="fill:var(--inorg)">Test ≤ Standard → passes</text></g>
''')

inorg_css = '''
:root{--accent:var(--inorg)}
.cl-lq,.fe-lq{transform-box:fill-box;transform-origin:center bottom;transform:scaleY(.38)}
.s2 .cl-lq,.s3 .fe-lq{transform:scaleY(1)}
.s3 .cl-op.t{opacity:.6}.s3 .cl-op.st{opacity:.92}.s3 .cl-liq{fill:#b9cdd9}
.s4 .cl-liq{fill:#2b3a44}.s4 .cl-op.t{opacity:.35}.s4 .cl-op.st{opacity:.6}
.s4 .fe-liq.t{fill:#dcbde9}.s4 .fe-liq.st{fill:#b07ccc}
.drip{animation:drip 1.1s ease-in infinite}
@keyframes drip{from{transform:translateY(0);opacity:1}to{transform:translateY(46px);opacity:0}}
#an-ndl{transform-box:view-box;transform-origin:400px 220px;transform:rotate(-71deg)}
.s1 #an-ndl{transform:rotate(-58deg)}
.s2 #an-ndl{transform:rotate(-42deg)}
.s1 #an-liq{fill:#ef7a3c}.s2 #an-liq{fill:#f2a93b}.s3 #an-liq{fill:#f2c33b}
.up{animation:up 1.8s ease-in infinite}.u2{animation-delay:.6s}.u3{animation-delay:1.2s}
@keyframes up{from{transform:translateY(0);opacity:1}to{transform:translateY(-160px);opacity:0}}
'''

page('inorganic-chemistry', 'Inorganic chemistry', 'Pharmaceutical inorganic chemistry',
     'Practical-manual reactions you can replay: limit tests and antacid chemistry, with every reagent and equation on the plate.',
     [chloride, antacid, iron], inorg_css)
print('pages written')
