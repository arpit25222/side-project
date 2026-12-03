from notes import notes_page
from exam_qs import E105
from quizzes import Q105
from plates_extra import soxhlet, percolation, steamdist, extraction_css

X = lambda y: 40 + (y - 1800) * 2.8
def ms(year, x_year, row, name, src, cls, anchor='start'):
    x = X(x_year); top = row < 170
    ty = row
    line = '<line x1="%.0f" y1="170" x2="%.0f" y2="%d" stroke="var(--mute)" stroke-dasharray="3 3"/>' % (x, x, row + (14 if top else -16))
    return ('<g class="%s">%s<circle cx="%.0f" cy="170" r="8" fill="#3a8a3a"/>'
            '<text class="lbl" x="%.0f" y="%d" text-anchor="%s">%s %s</text>'
            '<text class="lbl m" x="%.0f" y="%d" text-anchor="%s">%s</text></g>') % (
        cls, line, x, x, ty, anchor, name, year, x, ty + 18, anchor, src)

timeline = dict(id='milestones', short='Drug discovery milestones',
 title='Historical milestones in drug discovery from nature',
 sub='Eight landmark medicines that came from plants and microbes.',
 steps=[
  'Morphine (about 1804): Friedrich Sertürner isolated it from opium (Papaver somniferum), the first alkaloid ever isolated. Quinine (1820): Pelletier and Caventou isolated it from Cinchona bark, the classic antimalarial.',
  'Aspirin (1897): salicin from willow bark (Salix) led to salicylic acid; Felix Hoffmann at Bayer acetylated it to give acetylsalicylic acid, gentler on the stomach.',
  'Penicillin (1928): Alexander Fleming noticed that the mould Penicillium killed bacteria; Florey and Chain purified it in the 1940s, starting the antibiotic era.',
  'Cephalosporins (1945–48): Giuseppe Brotzu found them in the fungus Cephalosporium (now Acremonium) from Sardinian sewage. Warfarin (1948): bleeding in cattle fed spoiled sweet clover led Karl Link to dicoumarol and then warfarin, first a rat poison, later an anticoagulant.',
  'Taxol, or paclitaxel (1971): Wall and Wani described this anticancer diterpene from the bark of the Pacific yew (Taxus brevifolia). Artemisinin (1972): Tu Youyou isolated it from Artemisia annua, inspired by traditional Chinese texts; Nobel Prize 2015.',
  'The pattern: traditional use or a chance observation → isolation of the active compound → structure → improved synthetic or semi-synthetic drugs. Natural products remain a major source of new medicines.'],
 key='Pairs to remember: morphine–opium poppy, quinine–Cinchona, aspirin–willow, penicillin–Penicillium, cephalosporin–Acremonium, warfarin–sweet clover, taxol–Pacific yew, artemisinin–Artemisia annua.',
 svg='''<line x1="30" y1="170" x2="620" y2="170" stroke="var(--ink)" stroke-width="3"/>
''' + ''.join('<text class="lbl m" x="%.0f" y="200" text-anchor="middle">%d</text>' % (X(y), y) for y in (1800, 1850, 1900, 1950, 2000)) +
 ms(1804, 1804, 50, 'Morphine', 'opium poppy', 'on0') + ms(1820, 1820, 236, 'Quinine', 'Cinchona bark', 'on0') +
 ms(1897, 1897, 50, 'Aspirin', 'willow bark → synthesis', 'on1') + ms(1928, 1928, 236, 'Penicillin', 'Penicillium mould', 'on2') +
 ms('1945–48', 1945, 110, 'Cephalosporin', 'Acremonium fungus', 'on3') + ms(1948, 1948, 296, 'Warfarin', 'sweet clover', 'on3', 'end') +
 ms(1971, 1971, 50, 'Taxol', 'Pacific yew', 'on4') + ms(1972, 1972, 296, 'Artemisinin', 'Artemisia annua', 'on4') + '''
<text class="lbl on5" x="40" y="350" style="fill:#3a8a3a">Nature → isolate → identify structure → improve → medicine</text>
''')

def box(x, y, w, t, cls, fill='var(--card)', stroke='#3a8a3a'):
    return '<g class="%s"><rect x="%d" y="%d" width="%d" height="34" rx="6" fill="%s" stroke="%s" stroke-width="2"/><text class="lbl" x="%d" y="%d" text-anchor="middle">%s</text></g>' % (cls, x, y, w, fill, stroke, x + w // 2, y + 22, t)
def arrow(x1, y1, x2, y2, cls):
    return '<g class="%s"><line x1="%d" y1="%d" x2="%d" y2="%d" stroke="var(--mute)" stroke-width="2"/><circle cx="%d" cy="%d" r="3" fill="var(--mute)"/></g>' % (cls, x1, y1, x2, y2, x2, y2)

biosyn = dict(id='metabolites', short='Origin of metabolites',
 title='Where plant metabolites come from',
 sub='Primary metabolism feeds a few pathways that build all the secondary metabolites.',
 steps=[
  'Photosynthesis turns CO₂ and water into sugars (glucose). Sugars, amino acids, fatty acids and nucleic acids are primary metabolites: every plant needs them to live and grow.',
  'Breakdown of glucose (glycolysis) gives key building blocks: phosphoenolpyruvate and erythrose-4-phosphate, and acetyl-CoA.',
  'Shikimic acid pathway → aromatic amino acids (phenylalanine, tyrosine, tryptophan) → phenolics: flavonoids, tannins, lignans, coumarins.',
  'Acetate–malonate pathway (acetyl-CoA) → fatty acids and fixed oils, and polyketides such as anthraquinones (senna, aloe).',
  'Mevalonate and MEP pathways → isoprene (C5) units → terpenoids: monoterpenes (C10, volatile oils), diterpenes (C20, taxol), triterpenes (C30, saponins, steroids, cardiac glycoside aglycones) and carotenoids (C40).',
  'Amino acids (ornithine, lysine, phenylalanine, tyrosine, tryptophan) → alkaloids such as atropine, morphine and reserpine. Many secondary metabolites combine with sugars to form glycosides.'],
 key='Secondary metabolites are not needed for basic survival, occur in limited groups of plants, help defend against herbivores and microbes, and are the source of most plant drugs.',
 svg=box(240, 12, 160, 'CO₂ + H₂O → Glucose', 'on0', 'var(--soft)') +
  arrow(320, 46, 320, 70, 'on1') + box(210, 70, 220, 'PEP, erythrose-4-P, acetyl-CoA', 'on1') +
  arrow(250, 104, 100, 140, 'on2') + box(20, 140, 160, 'Shikimic acid path', 'on2') + arrow(100, 174, 100, 196, 'on2') + box(20, 196, 160, 'Aromatic amino acids', 'on2') +
  arrow(100, 230, 100, 252, 'on2') + box(20, 252, 160, 'Flavonoids, tannins', 'on2', '#e6f2e6') +
  arrow(320, 104, 320, 140, 'on3') + box(240, 140, 160, 'Acetate–malonate', 'on3') + arrow(320, 174, 320, 196, 'on3') + box(230, 196, 180, 'Fatty acids, fixed oils', 'on3', '#e6f2e6') + box(230, 236, 180, 'Anthraquinones', 'on3', '#e6f2e6') +
  arrow(400, 104, 540, 140, 'on4') + box(460, 140, 170, 'Mevalonate / MEP', 'on4') + arrow(545, 174, 545, 196, 'on4') + box(460, 196, 170, 'Isoprene (C5)', 'on4') + arrow(545, 230, 545, 252, 'on4') + box(450, 252, 180, 'Terpenoids, steroids', 'on4', '#e6f2e6') +
  arrow(100, 286, 100, 306, 'on5') + box(20, 306, 160, 'Alkaloids', 'on5', '#e6f2e6') + '<text class="lbl on5" x="200" y="328" style="fill:#3a8a3a">+ sugars → glycosides</text>')

barcode = dict(id='dna-barcoding', short='DNA barcoding',
 title='DNA barcoding to authenticate a herbal drug',
 sub='Is this powdered "chirata" really Swertia chirayita?',
 steps=[
  'Sample: a few milligrams of leaf, root or even powdered crude drug. Powders cannot be identified by shape, so DNA is used.',
  'DNA extraction: cells are broken open and DNA is purified from proteins, polysaccharides and polyphenols.',
  'PCR: a short, standard "barcode" region is copied millions of times using universal primers. Common plant barcodes: rbcL and matK (chloroplast), ITS2 (nuclear), psbA–trnH.',
  'Sequencing: the order of bases (A, T, G, C) in the barcode region is read.',
  'Comparison: the sequence is matched against reference databases (BOLD, GenBank). A near-perfect match confirms the species; a match to another species reveals substitution or adulteration.'],
 key='DNA barcoding confirms identity, even of powders, but not quality or the amount of active constituent; heavily processed extracts may have too little intact DNA.',
 svg=''.join('<g><rect class="dn%d" x="%d" y="20" width="112" height="40" rx="6" fill="var(--card)" stroke="var(--line)" stroke-width="2"/><text class="lbl" x="%d" y="45" text-anchor="middle">%s</text></g>' % (i, 12 + i * 124, 68 + i * 124, t) for i, t in enumerate(['Sample', 'DNA extraction', 'PCR', 'Sequencing', 'Database match'])) + '''
<g class="off1"><path d="M250 260 l70 -110 l70 110 z" fill="#c9b07a" stroke="#8a7440"/><text class="lbl" x="250" y="300">powdered crude drug</text></g>
<g class="on1 off2"><g stroke="#3a8a3a" stroke-width="4" fill="none"><path d="M260 140 C 300 170, 340 170, 380 140 C 340 110, 300 110, 260 140" opacity="0"/>
<path class="helix" d="M260 120 C 290 160, 350 120, 380 160 C 410 200, 470 160, 500 200"/><path class="helix" d="M260 160 C 290 120, 350 160, 380 120 C 410 160, 470 200, 500 160" stroke="#7fbf7f"/></g>
<text class="lbl" x="300" y="250">purified DNA</text></g>
<g class="on2 off3">''' + ''.join('<rect class="pcr" x="%d" y="%d" width="60" height="8" rx="4" fill="#3a8a3a" style="animation-delay:%.1fs"/>' % (180 + (k % 4) * 80, 120 + (k // 4) * 30, k * 0.15) for k in range(12)) + '''
<text class="lbl" x="200" y="250">barcode region copied: rbcL · matK · ITS2</text></g>
<g class="on3 off4"><text x="120" y="160" font-family="ui-monospace,monospace" font-size="20" font-weight="700"><tspan fill="#3a8a3a">ATG</tspan><tspan fill="#d7263d">TCC</tspan><tspan fill="#1f5fd6">GAA</tspan><tspan fill="#c46a10">CTG</tspan><tspan fill="#3a8a3a">ATA</tspan><tspan fill="#d7263d">GCT</tspan><tspan fill="#1f5fd6">TCA</tspan></text>
<text class="lbl" x="200" y="250">sequence read</text></g>
<g class="on4"><rect x="120" y="110" width="400" height="44" rx="6" fill="#e6f2e6" stroke="#3a8a3a" stroke-width="2"/><text class="lbl" x="136" y="137">Swertia chirayita · 99.8% match ✓ genuine</text>
<rect x="120" y="170" width="400" height="44" rx="6" fill="#fdecee" stroke="var(--patho)" stroke-width="2"/><text class="lbl" x="136" y="197">Andrographis paniculata match → adulterant ✗</text>
<text class="lbl m" x="120" y="250">example outcomes</text></g>
''')

swell = dict(id='swelling-index', short='Swelling index',
 title='Swelling index of a mucilage-containing drug',
 sub='A WHO / pharmacopoeial quality test, shown here for psyllium (ispaghula).',
 steps=[
  'Place 1 g of the drug (for example psyllium seeds, or husk where the monograph says so) in a 25 mL glass-stoppered measuring cylinder.',
  'Add 25 mL of water.',
  'Shake the cylinder thoroughly every 10 minutes for 1 hour, so all the particles are wetted.',
  'Allow it to stand for 3 hours. The mucilage absorbs water and the drug swells.',
  'Read the volume (mL) occupied by the swollen drug, including the attached mucilage. This volume per gram is the swelling index. Average of three determinations; a low value suggests adulteration, exhausted or old material.'],
 key='Swelling index is used for drugs with mucilage, gums and pectins (psyllium, fenugreek, linseed). The foaming index does the same job for saponin-containing drugs.',
 svg='''
<rect x="230" y="40" width="80" height="290" rx="8" fill="var(--glass)" stroke="var(--mute)" stroke-width="2"/>
<rect x="244" y="26" width="52" height="16" rx="4" fill="var(--mute)"/>
''' + ''.join('<line x1="230" y1="%d" x2="%d" y2="%d" stroke="var(--mute)"/><text class="lbl m" x="196" y="%d">%d</text>' % (326 - v * 11, 246 if v % 5 else 252, 326 - v * 11, 330 - v * 11, v) for v in range(0, 26, 5)) + '''
<rect id="sw-wat" class="on1" x="234" y="51" width="72" height="275" fill="#cfe3f5" opacity=".8"/>
<rect id="sw-drug" x="234" y="304" width="72" height="22" fill="#d9c89a"/>
<g class="on2 off3"><path d="M340 120 q20 20 0 40 q-20 20 0 40" fill="none" stroke="var(--ink)" stroke-width="2"/><text class="lbl" x="360" y="160">shake every 10 min × 1 h</text></g>
<text class="lbl on3 off4" x="340" y="160">stand 3 h → mucilage swells</text>
<g class="on4"><line x1="310" y1="194" x2="400" y2="194" stroke="#3a8a3a" stroke-width="2"/><text class="lbl" x="406" y="190" style="fill:#3a8a3a">read volume</text><text class="lbl m" x="406" y="210">(example: 12 mL from 1 g)</text></g>
<text class="lbl" x="216" y="352">25 mL cylinder</text>
<text class="lbl off1" x="340" y="300">1 g drug</text><text class="lbl on1 off2" x="340" y="100">+ 25 mL water</text>
''')

css = '''
.helix{stroke-dasharray:8 6;animation:dash 2s linear infinite}
@keyframes dash{to{stroke-dashoffset:-56}}
.pcr{animation:pop .9s ease-out both}
@keyframes pop{from{opacity:0;transform:translateX(-20px)}}
.dn0{stroke:#3a8a3a!important;fill:#e6f2e6!important}
.s1 .dn0{stroke:var(--line)!important;fill:var(--card)!important}
.s1 .dn1,.s2 .dn2,.s3 .dn3,.s4 .dn4{stroke:#3a8a3a!important;fill:#e6f2e6!important}
.s2 .dn1,.s3 .dn2,.s4 .dn3{stroke:var(--line)!important;fill:var(--card)!important}
#sw-drug{transform-box:fill-box;transform-origin:center bottom}
.s3 #sw-drug{transform:scaleY(6)}
'''

U1 = '''
<h3>Definition, history and scope</h3>
<div class="def"><b>Definition</b>Pharmacognosy (Greek <i>pharmakon</i>, drug, and <i>gnosis</i>, knowledge) is the study of drugs of natural origin — plants, animals, microbes, marine organisms and minerals — covering their sources, identification, cultivation, collection, chemistry, quality control and uses.</div>
<p>The term is generally credited to C. A. Seydler (1815). Early pharmacognosy was mainly descriptive (identifying crude drugs by appearance and microscopy). <b>Present status:</b> it now includes phytochemistry, biosynthesis, plant biotechnology, standardisation of herbal products, DNA-based identification and the search for new drug leads.</p>
<p><b>Scope:</b> authentication and standardisation of herbal raw materials and products; discovery of new drugs (about a quarter to a third of modern drugs come directly or indirectly from natural products); conservation and cultivation of medicinal plants; nutraceuticals, cosmetics and food supplements; the scientific basis for traditional medicine (AYUSH); industries making extracts, essential oils, gums and enzymes.</p>

<h3>Sources of drugs</h3>
<table><tr><th>Source</th><th>Examples</th></tr>
<tr><td>Plants</td><td>Digoxin (Digitalis), morphine (opium poppy), quinine (Cinchona), atropine (Atropa belladonna), vincristine (Catharanthus)</td></tr>
<tr><td>Animals</td><td>Insulin (formerly from pig or cattle pancreas), heparin, cod liver oil, beeswax, lanolin (wool fat), honey, musk</td></tr>
<tr><td>Microbes</td><td>Antibiotics (penicillin, streptomycin), enzymes (streptokinase), statins (lovastatin from Aspergillus), ciclosporin</td></tr>
<tr><td>Marine organisms</td><td>Cytarabine (from sponge nucleosides), ziconotide (cone snail toxin), trabectedin (sea squirt), omega-3 fish oils, agar and alginates (seaweeds)</td></tr>
<tr><td>Minerals</td><td>Kaolin, talc, bentonite, calamine, chalk</td></tr>
<tr><td>Plant tissue culture</td><td>Shikonin (commercial cell culture), paclitaxel by plant cell fermentation; also micropropagation of rare plants</td></tr></table>

<h3>Historical milestones in drug discovery</h3>
{{plate:milestones}}

<h3>Herbal and traditional pharmacopoeias</h3>
<table><tr><th>Pharmacopoeia</th><th>Notes</th></tr>
<tr><td>Indian Pharmacopoeia (IP)</td><td>Official standards book for India; includes monographs on herbs and herbal products</td></tr>
<tr><td>British Herbal Pharmacopoeia (BHP)</td><td>Published by the British Herbal Medicine Association; monographs for herbal drugs used in the UK</td></tr>
<tr><td>USP Herbal Medicines Compendium and Dietary Supplements</td><td>USP standards for botanical ingredients and dietary supplements</td></tr>
<tr><td>Ayurvedic Pharmacopoeia of India (API)</td><td>Ministry of AYUSH; standards for single drugs (Part I) and formulations (Part II) used in Ayurveda</td></tr>
<tr><td>Unani Pharmacopoeia of India (UPI)</td><td>Standards for single drugs and formulations used in Unani medicine</td></tr>
<tr><td>American Herbal Pharmacopoeia (AHP)</td><td>Independent, detailed monographs on botanicals (identity, analysis, therapeutics, safety)</td></tr></table>

<h3>Official and non-official; codified and non-codified drugs</h3>
<ul><li><b>Official drugs</b> are those included in a pharmacopoeia (e.g. senna in IP); <b>non-official</b> drugs are not, even if widely used.</li>
<li><b>Codified drugs</b> are documented in classical texts of a system of medicine (Ayurveda, Siddha, Unani); <b>non-codified</b> drugs are folk or tribal remedies passed on orally.</li></ul>

<h3>Classification of crude drugs</h3>
<table><tr><th>System</th><th>Basis and example</th><th>Merits</th><th>Limitations</th></tr>
<tr><td>Alphabetical</td><td>By Latin or English name (used in pharmacopoeias)</td><td>Simple, quick to locate a drug</td><td>No relation to source, chemistry or use</td></tr>
<tr><td>Morphological</td><td>By the part used: leaves (senna), barks (cinnamon), roots (rauwolfia), fruits, seeds, flowers; organised vs unorganised drugs (gums, resins, oils, latex, extracts)</td><td>Useful for identification and for students learning crude drugs</td><td>Says nothing about chemistry or action</td></tr>
<tr><td>Taxonomical</td><td>By botanical classification: kingdom → family → genus → species (e.g. Solanaceae: belladonna, datura, ashwagandha)</td><td>Shows natural relationships</td><td>Does not reflect chemistry or uses</td></tr>
<tr><td>Chemical</td><td>By main active constituent: alkaloids, glycosides, tannins, volatile oils, resins</td><td>Useful for phytochemical study and analysis</td><td>Drugs with several types of constituents are hard to place</td></tr>
<tr><td>Pharmacological (therapeutic)</td><td>By action: laxatives (senna, aloe), cardiotonics (digitalis), expectorants (vasaka)</td><td>Most useful clinically</td><td>One drug may have several actions</td></tr>
<tr><td>Chemotaxonomic</td><td>By chemical similarity within taxonomic groups (tropane alkaloids in Solanaceae)</td><td>Links chemistry with taxonomy; helps find new sources</td><td>Still developing; exceptions exist</td></tr></table>
'''

U2 = '''
<h3>Methods of plant cultivation</h3>
<ul><li><b>Sexual propagation (seeds):</b> cheap and easy; used for most annual herbs (fennel, coriander, isapgol). Offspring vary.</li>
<li><b>Asexual (vegetative) propagation:</b> cuttings (stem, root), layering, grafting, budding, and underground organs such as rhizomes (ginger, turmeric), tubers and bulbs (garlic). Produces identical plants with the same chemical quality.</li>
<li><b>Micropropagation (plant tissue culture):</b> many plants from small explants in sterile nutrient media; useful for rare, slow-growing and endangered species.</li></ul>
<p><b>Advantages of cultivation over wild collection:</b> correct identity, uniform quality and yield, less adulteration, planned harvesting at the right time, mechanisation, protection of wild populations, and improvement by selection and breeding.</p>

<h3>Good Agricultural and Collection Practices (WHO GACP, 2003)</h3>
<p>Guidelines to produce medicinal plant material of consistent quality and safety:</p>
<ul><li>Correct botanical identity and documented propagation material.</li>
<li>Site selection away from pollution (industry, heavy metals, pesticides); suitable climate and soil.</li>
<li>Controlled irrigation, fertilisers (preferably organic) and minimal, documented pesticide use.</li>
<li>Harvesting at the optimal stage, in suitable weather, with clean tools; wild collection only sustainably and with permits.</li>
<li>Trained, healthy personnel with good hygiene.</li>
<li>Primary processing (washing, drying, garbling) promptly and hygienically; proper packaging, labelling and storage.</li>
<li>Full documentation and traceability of each batch.</li></ul>

<h3>Factors influencing cultivation, collection and storage</h3>
<table><tr><th>Factor</th><th>Effect and examples</th></tr>
<tr><td>Altitude</td><td>Cinchona and tea grow better at high altitude; kutki and chirata are alpine Himalayan plants</td></tr>
<tr><td>Temperature and rainfall</td><td>Affect growth and constituent content (volatile oil yield rises in warm, dry conditions)</td></tr>
<tr><td>Light and day length</td><td>Influence flowering and metabolite production</td></tr>
<tr><td>Soil</td><td>Texture, pH, drainage and nutrients (nitrogen fertilisers can raise alkaloid content in some plants)</td></tr>
<tr><td>Pests and diseases</td><td>Reduce yield and quality</td></tr>
<tr><td>Time of collection</td><td>Leaves just before or at flowering; barks in spring; roots and rhizomes in autumn or after the aerial parts die; flowers before full bloom; fruits and seeds when ripe</td></tr>
<tr><td>Drying</td><td>Reduces moisture to stop enzymes and microbes; sun, shade (for aromatic and coloured drugs) or artificial drying</td></tr>
<tr><td>Storage</td><td>Cool, dry, dark, airtight containers; protect from insects, rodents, moisture and light; old stock loses potency</td></tr></table>

<h3>Plant hormones and their applications</h3>
<table><tr><th>Hormone</th><th>Main effects</th><th>Uses in medicinal plant cultivation</th></tr>
<tr><td>Auxins (IAA, IBA, NAA)</td><td>Cell elongation, root formation, apical dominance</td><td>Rooting of cuttings, preventing fruit drop, tissue culture media</td></tr>
<tr><td>Gibberellins (GA₃)</td><td>Stem elongation, seed germination, breaking dormancy</td><td>Better germination and growth; increased biomass</td></tr>
<tr><td>Cytokinins (kinetin, BAP)</td><td>Cell division, shoot formation, delay ageing</td><td>Shoot multiplication in tissue culture</td></tr>
<tr><td>Abscisic acid</td><td>Dormancy, stomatal closure, stress responses</td><td>Seed storage, stress tolerance</td></tr>
<tr><td>Ethylene (ethephon)</td><td>Fruit ripening, latex flow, leaf fall</td><td>Increases latex yield (rubber; also studied in opium poppy)</td></tr></table>

<h3>Polyploidy, mutation and hybridisation</h3>
<ul><li><b>Polyploidy:</b> more than two sets of chromosomes, usually induced by <b>colchicine</b>. Polyploid plants are often larger with bigger organs and can contain more secondary metabolites (reported for Datura, Atropa and some mints), though not always.</li>
<li><b>Mutation:</b> sudden heritable change caused by physical (X-rays, gamma rays, UV) or chemical (ethyl methanesulphonate, EMS) mutagens. Useful mutants are selected, e.g. opium poppy varieties rich in thebaine with little morphine.</li>
<li><b>Hybridisation:</b> crossing two genetically different plants to combine useful traits, e.g. Cinchona hybrids (high quinine with hardiness), hybrid mints and Digitalis species.</li></ul>

<h3>Conservation of medicinal plants</h3>
<table><tr><th>In-situ (in the natural habitat)</th><th>Ex-situ (outside the habitat)</th></tr>
<tr><td>National parks, wildlife sanctuaries, biosphere reserves, sacred groves, Medicinal Plants Conservation Areas</td><td>Botanical and herbal gardens, field gene banks, seed banks, tissue culture and cryopreservation, cultivation by farmers</td></tr></table>
<p><b>Strategies for value addition:</b> cultivation in place of wild collection; good post-harvest processing and grading; making standardised extracts and GMP-certified products; organic and fair-trade certification; buy-back arrangements and farmer cooperatives; support from the National Medicinal Plants Board (NMPB).</p>
<p><b>Eco-pharmacognosy</b> is the sustainable study and use of natural medicines: getting drugs from nature without destroying biodiversity. Principles include sustainable harvesting (renewable parts such as leaves rather than whole roots), cultivation and biotechnological production, protection of habitats, fair benefit-sharing with local communities, and respect for traditional knowledge.</p>
<table><tr><th>Endangered plant</th><th>Source and constituents</th><th>Threat and conservation</th></tr>
<tr><td>Kutki</td><td>Picrorhiza kurroa (Plantaginaceae), rhizomes and roots; alpine Himalaya (about 3,000–5,000 m); iridoid glycosides picroside I and II (kutkin)</td><td>Over-harvesting of underground parts and slow growth; conserved by cultivation, micropropagation, regulated collection and protected areas</td></tr>
<tr><td>Chirata</td><td>Swertia chirayita (Gentianaceae), whole plant; temperate Himalaya; bitter secoiridoids (amarogentin, swertiamarin) and xanthones</td><td>Uprooting whole plants before seeds set, habitat loss; conserved by cultivation, seed banks, tissue culture and harvesting after seed set</td></tr></table>
'''

U3 = '''
<h3>Adulteration of drugs of natural origin</h3>
<div class="def"><b>Definition</b>Adulteration is the debasement of a drug by substituting or mixing it, fully or partly, with inferior, spoiled, cheaper or harmful material, deliberately or by accident.</div>
<table><tr><th>Type</th><th>Examples</th></tr>
<tr><td>Substitution with inferior varieties or related species</td><td>Indian senna replaced by other Cassia species; Indian ipecac for Brazilian ipecac</td></tr>
<tr><td>Substitution with exhausted drugs</td><td>Ginger, cloves or saffron with their constituents already extracted, sometimes recoloured</td></tr>
<tr><td>Substitution with superficially similar but cheaper material</td><td>Saffron with dyed corn silk, safflower or marigold petals</td></tr>
<tr><td>Addition of worthless heavier material</td><td>Sand and stones in asafoetida; brick powder in chilli powder</td></tr>
<tr><td>Adding synthetic chemicals</td><td>Synthetic dyes for colour; undeclared drugs in "herbal" products</td></tr>
<tr><td>Deteriorated or spoiled drugs</td><td>Mouldy, insect-damaged or old material</td></tr>
<tr><td>Unintentional adulteration</td><td>Confusion of vernacular names, careless collection, wrong plant parts</td></tr></table>

<h3>Evaluation of crude drugs</h3>
<table><tr><th>Method</th><th>What is examined</th></tr>
<tr><td>Organoleptic (morphological)</td><td>Colour, odour, taste, size, shape, surface, texture and fracture (fibrous, splintery, short)</td></tr>
<tr><td>Microscopic: qualitative</td><td>Characteristic structures: trichomes, stomata (anomocytic, anisocytic, diacytic, paracytic), calcium oxalate crystals, starch grains, fibres, vessels</td></tr>
<tr><td>Microscopic: quantitative</td><td>Stomatal number, stomatal index (S / (E + S) × 100), palisade ratio, vein-islet number, vein-termination number; lycopodium spore method for powdered drugs</td></tr>
<tr><td>Physical</td><td>Moisture content, ash values, extractive values, viscosity, optical rotation, refractive index, melting point, swelling and foaming</td></tr>
<tr><td>Chemical</td><td>Identity tests for constituents and assays (alkaloid content, volatile oil content)</td></tr>
<tr><td>Biological</td><td>Bioassays on animals, tissues or microbes when chemical methods are not adequate (historically digitalis potency)</td></tr></table>

<h3>Physicochemical parameters (WHO guidelines)</h3>
<table><tr><th>Parameter</th><th>Meaning and significance</th></tr>
<tr><td>Extractive values</td><td>Amount of material extracted by a solvent (water-soluble, alcohol-soluble); detects exhausted or adulterated drugs</td></tr>
<tr><td>Moisture content (loss on drying)</td><td>Excess water encourages microbes and hydrolysis; Karl Fischer method or toluene distillation for drugs with volatile oil</td></tr>
<tr><td>Foreign organic matter</td><td>Other parts of the plant or other organisms; usually limited to about 2%</td></tr>
<tr><td>Ash values</td><td>Total ash (all inorganic residue after ignition), acid-insoluble ash (mainly silica, i.e. sand and soil contamination), water-soluble ash, sulphated ash</td></tr>
<tr><td>Bitterness value</td><td>Compared with quinine hydrochloride as the bitter standard; for bitter drugs such as gentian and chirata</td></tr>
<tr><td>Foaming index</td><td>Dilution of a decoction that still gives 1 cm of foam after shaking; measures saponins</td></tr>
<tr><td>Haemolytic activity</td><td>Saponins haemolyse red blood cells; activity compared with a reference saponin</td></tr>
<tr><td>Swelling index</td><td>Volume (mL) taken up by 1 g of drug after swelling in water; for mucilage-containing drugs</td></tr>
<tr><td>Viscosity</td><td>For gums and mucilages</td></tr>
<tr><td>Optical rotation, refractive index</td><td>For volatile oils, fixed oils and sugars; detect adulteration of oils</td></tr>
<tr><td>Acid value</td><td>mg of KOH needed to neutralise the free fatty acids in 1 g of fat or oil; high values indicate rancidity</td></tr>
<tr><td>Saponification value</td><td>mg of KOH needed to saponify 1 g of fat or oil; indicates the average chain length of fatty acids</td></tr></table>
{{plate:swelling-index}}

<h3>DNA barcoding</h3>
<p>Identification of a species from a short, standardised region of its DNA, much like a product barcode. It is valuable for powdered or processed drugs that cannot be identified by appearance or microscopy.</p>
{{plate:dna-barcoding}}
'''

U4 = '''
<h3>Plant metabolites</h3>
<p><b>Metabolites</b> are the intermediates and products of metabolism.</p>
<table><tr><th>Feature</th><th>Primary metabolites</th><th>Secondary metabolites</th></tr>
<tr><td>Role</td><td>Essential for growth, development and reproduction</td><td>Not essential for basic life; defence, attraction, adaptation</td></tr>
<tr><td>Distribution</td><td>In all plants</td><td>In limited groups (species-specific)</td></tr>
<tr><td>Amount</td><td>Large</td><td>Usually small</td></tr>
<tr><td>Examples</td><td>Carbohydrates, proteins, lipids, nucleic acids</td><td>Alkaloids, glycosides, flavonoids, tannins, terpenoids, volatile oils, resins</td></tr></table>
{{plate:metabolites}}
<table><tr><th>Class</th><th>General properties</th><th>Drug examples</th><th>Identification tests</th></tr>
<tr><td>Carbohydrates</td><td>Polyhydroxy aldehydes or ketones; mono-, di- and polysaccharides; gums and mucilages swell in water</td><td>Acacia, tragacanth, agar, starch, honey, isapgol</td><td>Molisch test (violet ring); iodine for starch (blue)</td></tr>
<tr><td>Proteins</td><td>Polymers of amino acids; include enzymes</td><td>Papain, bromelain, gelatin</td><td>Biuret test (violet), Millon's test</td></tr>
<tr><td>Lipids</td><td>Esters of fatty acids: fixed oils (liquid), fats (solid), waxes</td><td>Castor oil, olive oil, beeswax, wool fat</td><td>Translucent spot on paper; saponification</td></tr>
<tr><td>Alkaloids</td><td>Basic, nitrogen-containing (often in a heterocyclic ring), usually bitter, strongly active; form salts with acids</td><td>Morphine, quinine, atropine, caffeine, reserpine, vincristine</td><td>Dragendorff's (orange-red), Mayer's (cream), Wagner's (reddish brown), Hager's (yellow) precipitates</td></tr>
<tr><td>Glycosides</td><td>Sugar (glycone) joined to a non-sugar (aglycone) by a glycosidic bond; hydrolysed by acids or enzymes</td><td>Cardiac (digoxin), anthraquinone (senna, aloe), saponin (liquorice), cyanogenetic (bitter almond), flavonoid (rutin)</td><td>Borntrager's (anthraquinones, pink), Keller–Killiani and Legal tests (cardiac glycosides)</td></tr>
<tr><td>Flavonoids</td><td>Polyphenols with a C6–C3–C6 skeleton; yellow pigments; antioxidant</td><td>Quercetin, rutin, silymarin (milk thistle)</td><td>Shinoda test (Mg + HCl gives pink-red)</td></tr>
<tr><td>Tannins</td><td>Polyphenols that precipitate proteins; astringent; hydrolysable (gallotannins) or condensed</td><td>Catechu, myrobalan, amla</td><td>Ferric chloride (blue-black or green), gelatin test (precipitate)</td></tr>
<tr><td>Terpenoids</td><td>Built from isoprene (C5) units: mono- (C10), sesqui- (C15), di- (C20), tri- (C30), tetraterpenoids (C40)</td><td>Menthol, artemisinin, taxol, glycyrrhizin, carotenoids</td><td>Salkowski test for steroids and triterpenes</td></tr>
<tr><td>Volatile oils</td><td>Odorous, evaporate at room temperature, mostly terpenes and phenylpropanoids; obtained by steam distillation</td><td>Peppermint (menthol), clove (eugenol), eucalyptus (cineole)</td><td>Leave no permanent spot on paper; characteristic odour</td></tr>
<tr><td>Resins</td><td>Amorphous solids or semisolids, insoluble in water, soluble in alcohol; oleoresins, gum resins, balsams (contain benzoic or cinnamic acid)</td><td>Colophony, benzoin, myrrh, ginger oleoresin</td><td>Burn with a smoky flame; soften on heating</td></tr></table>

<h3>Extraction of crude drugs</h3>
<p><b>Extraction</b> separates the active constituents of a crude drug from the inert material using a selective solvent (the <b>menstruum</b>); the exhausted residue is the <b>marc</b>. The choice of method depends on the nature of the drug, the stability of its constituents (heat-sensitive or not), the solvent and the cost.</p>
<table><tr><th>Method</th><th>Principle</th><th>Used for</th></tr>
<tr><td>Infusion</td><td>Drug soaked in cold or boiling water for a short time</td><td>Soft, readily soluble constituents (fresh infusions, tea)</td></tr>
<tr><td>Decoction</td><td>Drug boiled in water for about 15 minutes</td><td>Hard, woody, heat-stable, water-soluble drugs (Ayurvedic kwatha)</td></tr>
<tr><td>Maceration</td><td>Drug soaked in solvent in a closed vessel for days with shaking, then strained and pressed</td><td>Unorganised drugs, soft tissues, tinctures</td></tr>
<tr><td>Digestion</td><td>Maceration with gentle heat (about 35–40 °C)</td><td>When moderate heat improves solubility</td></tr>
<tr><td>Percolation</td><td>Fresh solvent flows slowly through a packed column of drug</td><td>Potent tinctures and liquid extracts</td></tr>
<tr><td>Soxhlet (continuous hot) extraction</td><td>Hot solvent repeatedly cycles through the drug by evaporation, condensation and siphoning</td><td>Exhaustive extraction of heat-stable constituents (fixed oils, many phytochemicals)</td></tr>
<tr><td>Steam distillation</td><td>Volatile constituents distil with steam below 100 °C</td><td>Volatile oils</td></tr>
<tr><td>Modern methods</td><td>Supercritical fluid extraction (CO₂), ultrasound- and microwave-assisted extraction</td><td>Fast, low-solvent, gentle extraction (caffeine removal, essential oils)</td></tr></table>
{{plate:percolation}}
{{plate:soxhlet}}
{{plate:steam-distillation}}

<h3>Traditional systems of medicine</h3>
<table><tr><th>System</th><th>Basic principle of treatment</th><th>Typical dosage forms</th></tr>
<tr><td>Ayurveda</td><td>Health is the balance of three doshas (vata, pitta, kapha) built from five elements (panchamahabhuta). Treatment by shodhana (purification, e.g. panchakarma), shamana (palliation with drugs and diet), and rasayana (rejuvenation)</td><td>Churna (powder), kwatha or kashaya (decoction), asava and arishta (self-fermented liquids), vati or gutika (pills), avaleha (semi-solid, e.g. Chyawanprash), ghrita (medicated ghee), taila (medicated oil), bhasma (calcined metals and minerals), arka (distillate)</td></tr>
<tr><td>Siddha</td><td>Tamil system; balance of three humours (vatham, pitham, kabam); strong use of metals and minerals</td><td>Chendooram, parpam, kudineer (decoction), lehyam</td></tr>
<tr><td>Unani</td><td>Greek–Arabic (Hippocrates, Avicenna); balance of four humours (blood, phlegm, yellow bile, black bile) and temperament (mizaj); treatment by regimen, diet, drugs and surgery</td><td>Majoon, khamira, jawarish, sharbat, arq, safoof, itrifal</td></tr>
<tr><td>Homoeopathy</td><td>Samuel Hahnemann; "like cures like" (similia similibus curentur), single remedy, minimum dose, potentisation by serial dilution and shaking</td><td>Mother tinctures, dilutions (potencies), globules, triturations</td></tr>
<tr><td>Yoga and Naturopathy, Sowa-Rigpa</td><td>Lifestyle, diet, exercise, natural healing; Sowa-Rigpa is the Tibetan (Amchi) system</td><td>Diet and lifestyle; herbal pills (Sowa-Rigpa)</td></tr>
<tr><td>Traditional Chinese Medicine (TCM)</td><td>Balance of yin and yang, flow of qi, five phases (wood, fire, earth, metal, water); herbs, acupuncture, diet</td><td>Decoctions, pills, powders, granules, plasters</td></tr></table>
<p>AYUSH = Ayurveda, Yoga and Naturopathy, Unani, Siddha, Sowa-Rigpa and Homoeopathy.</p>
<p><b>Role of pharmacognosy in allopathy and traditional medicine:</b> correct identification and authentication of raw materials; standardisation and quality control (WHO, API, UPI monographs); detecting adulteration; safety and pharmacovigilance of herbal products; scientific validation of traditional claims; discovery of new drugs from traditional knowledge ("reverse pharmacology"), e.g. reserpine from Rauwolfia in Ayurveda and artemisinin from TCM; and the development of GMP-quality herbal medicines.</p>
'''

U5 = '''
<h3>Phyto-therapeutic agents</h3>
<p>Learn each drug as: biological source (botanical name, family, part used) → major constituents → uses.</p>
<table><tr><th>Drug</th><th>Biological source</th><th>Major constituents</th><th>Uses</th></tr>
<tr><th colspan="4">Adaptogens and immunomodulators</th></tr>
<tr><td>Ashwagandha</td><td>Roots of Withania somnifera, Solanaceae</td><td>Withanolides (withaferin A), alkaloids</td><td>Adaptogen, anti-stress, immunomodulator, general tonic (rasayana)</td></tr>
<tr><td>Tulsi (holy basil)</td><td>Leaves of Ocimum tenuiflorum (O. sanctum), Lamiaceae</td><td>Volatile oil (eugenol), ursolic and rosmarinic acids</td><td>Adaptogen, immunomodulator, cough and cold, antimicrobial</td></tr>
<tr><td>Amla</td><td>Fruits of Phyllanthus emblica (Emblica officinalis), Phyllanthaceae</td><td>Vitamin C, tannins (emblicanins, gallic acid)</td><td>Antioxidant, immunity, rasayana (Chyawanprash)</td></tr>
<tr><th colspan="4">Hepatoprotectives</th></tr>
<tr><td>Milk thistle</td><td>Fruits (seeds) of Silybum marianum, Asteraceae</td><td>Silymarin (silybin and other flavonolignans)</td><td>Liver protection in hepatitis, cirrhosis, toxic liver damage</td></tr>
<tr><td>Kutki</td><td>Rhizomes and roots of Picrorhiza kurroa, Plantaginaceae</td><td>Iridoid glycosides picroside I and II (kutkin)</td><td>Hepatoprotective, choleretic, immunomodulator</td></tr>
<tr><th colspan="4">Cardiovascular drugs</th></tr>
<tr><td>Garlic</td><td>Bulbs of Allium sativum, Amaryllidaceae</td><td>Alliin, converted by the enzyme alliinase into allicin when crushed; ajoene</td><td>Lowers cholesterol and BP, antiplatelet, antimicrobial</td></tr>
<tr><td>Arjuna</td><td>Stem bark of Terminalia arjuna, Combretaceae</td><td>Triterpenoids (arjunolic acid), flavonoids, tannins</td><td>Cardioprotective (angina, heart failure), lowers lipids</td></tr>
<tr><th colspan="4">Antidiabetics</th></tr>
<tr><td>Gymnema (gurmar)</td><td>Leaves of Gymnema sylvestre, Apocynaceae</td><td>Gymnemic acids (triterpenoid saponins), gurmarin</td><td>Lowers blood glucose; temporarily abolishes sweet taste ("sugar destroyer")</td></tr>
<tr><td>Fenugreek</td><td>Seeds of Trigonella foenum-graecum, Fabaceae</td><td>Mucilage (galactomannan), 4-hydroxyisoleucine, trigonelline, diosgenin</td><td>Lowers glucose and lipids, galactagogue, source of diosgenin for steroids</td></tr>
<tr><th colspan="4">Anti-inflammatory and analgesic</th></tr>
<tr><td>Turmeric</td><td>Rhizomes of Curcuma longa, Zingiberaceae</td><td>Curcuminoids (curcumin), volatile oil (turmerones)</td><td>Anti-inflammatory, antioxidant, wound healing, antiseptic</td></tr>
<tr><td>Boswellia (salai guggul)</td><td>Oleo-gum resin of Boswellia serrata, Burseraceae</td><td>Boswellic acids (AKBA)</td><td>Arthritis and inflammation (inhibits 5-lipoxygenase)</td></tr>
<tr><th colspan="4">CNS drugs</th></tr>
<tr><td>Brahmi</td><td>Whole plant of Bacopa monnieri, Plantaginaceae</td><td>Bacosides A and B (triterpenoid saponins)</td><td>Memory enhancer (nootropic), anxiolytic</td></tr>
<tr><th colspan="4">Antimicrobials and antivirals</th></tr>
<tr><td>Giloy (guduchi)</td><td>Stems of Tinospora cordifolia, Menispermaceae</td><td>Diterpenoid lactones, glycosides (cordifolioside), alkaloids (berberine)</td><td>Immunomodulator, fever, antidiabetic</td></tr>
<tr><td>Neem</td><td>Leaves, bark and seed oil of Azadirachta indica, Meliaceae</td><td>Limonoids (azadirachtin, nimbin, nimbidin)</td><td>Antibacterial, antifungal, skin diseases, insecticide</td></tr>
<tr><td>Andrographis (kalmegh)</td><td>Aerial parts of Andrographis paniculata, Acanthaceae</td><td>Andrographolide (diterpene lactone)</td><td>Common cold and fever, liver disorders, bitter tonic</td></tr>
<tr><th colspan="4">Gastrointestinal</th></tr>
<tr><td>Psyllium (isapgol)</td><td>Seeds and seed husk of Plantago ovata, Plantaginaceae</td><td>Mucilage (arabinoxylans)</td><td>Bulk laxative, constipation, IBS, lowers cholesterol; take with plenty of water</td></tr>
<tr><th colspan="4">Dermatological</th></tr>
<tr><td>Aloe</td><td>Leaves of Aloe vera (A. barbadensis), Asphodelaceae</td><td>Gel: polysaccharides (acemannan). Latex: anthraquinone glycosides (barbaloin)</td><td>Gel for burns, wounds and moisturising; latex is a strong purgative</td></tr>
<tr><th colspan="4">Women's health</th></tr>
<tr><td>Chasteberry</td><td>Fruits of Vitex agnus-castus, Lamiaceae</td><td>Iridoids (agnuside), flavonoids (casticin), diterpenes</td><td>Premenstrual syndrome, breast pain, cycle irregularity (dopaminergic, lowers prolactin)</td></tr>
<tr><td>Shatavari</td><td>Tuberous roots of Asparagus racemosus, Asparagaceae</td><td>Steroidal saponins (shatavarins)</td><td>Female reproductive tonic, galactagogue, adaptogen</td></tr>
<tr><th colspan="4">Respiratory</th></tr>
<tr><td>Vasaka (adulsa)</td><td>Leaves of Justicia adhatoda (Adhatoda vasica), Acanthaceae</td><td>Quinazoline alkaloids vasicine and vasicinone</td><td>Expectorant and bronchodilator in cough and asthma; vasicine is the lead for bromhexine and ambroxol</td></tr></table>
<div class="tip"><b>Exam tip:</b> family names have changed in modern classification. If your textbook uses the older name (for example Liliaceae for garlic and aloe, Euphorbiaceae for amla, Scrophulariaceae for kutki and brahmi, Asclepiadaceae for gymnema), write the one your teacher uses, and mention the other if you can.</div>
'''

notes_page('bp105t', 'BP105T', 'Introduction to Pharmacognosy',
 'Exam-ready notes for all five units, with animations for drug discovery milestones, the swelling index test, DNA barcoding, the origin of plant metabolites and drug extraction (percolation, Soxhlet, steam distillation).',
 [('Fundamentals of pharmacognosy', '10 hours', U1),
  ('Cultivation, collection, processing, storage and conservation', '8 hours', U2),
  ('Quality control of drugs of natural origin (WHO guidelines)', '8 hours', U3),
  ('Plant metabolites, extraction and traditional systems of medicine', '12 hours', U4),
  ('Phyto-therapeutic agents', '7 hours', U5)],
 [timeline, swell, barcode, biosyn, percolation, soxhlet, steamdist], css + extraction_css, accent='#3a8a3a', quiz=Q105, exam=E105)
