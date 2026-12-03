import os
from notes import HEAD, nav2, SITE
S=[('bp101t','BP101T','Basics of Python Programming for Pharmaceutical Sciences','Variables to Pandas and Matplotlib, with pharmacy examples','var(--inorg)'),
   ('bp102t','BP102T','General Pharmacy','Profession, pharmacopoeias, calculations and dosage forms','var(--pharm)'),
   ('bp103t','BP103T','Healthcare Psychology and Communication Skills','Psychology in healthcare and patient communication','#8a4fae'),
   ('bp104t','BP104T','Human Anatomy, Physiology and Pathophysiology I','Cell, tissues, skin, bones, blood, nerves, senses and heart','var(--patho)'),
   ('bp105t','BP105T','Introduction to Pharmacognosy','Crude drugs, cultivation, quality control, metabolites, herbal drugs','#3a8a3a'),
   ('bp106t','BP106T','Pharmaceutical Inorganic and Analytical Chemistry','Errors, limit tests, buffers, titrations and inorganic drugs','var(--inorg)')]
out=HEAD%('Semester 1 notes','B.Pharm NEP 2020 Semester 1 notes with animations','../','')+nav2(1,'Semester 1 notes')
out+='<header class="head"><span class="ccode">B.Pharm (NEP 2020)</span><h1>Semester 1 notes</h1><p>Unit-wise, exam-ready notes for every Semester 1 theory subject, with animations for the hard concepts. Pick a subject.</p></header><main><div class="subj">'
for slug,code,title,desc,c in S:
    ready=os.path.exists(os.path.join(SITE,'sem1',slug,'index.html'))
    if ready: out+='<a href="%s/index.html" style="--c:%s" data-progress="%s"><b>%s</b><h2>%s</h2><p>%s</p><div class="pbar"><i></i></div><p class="ptext">0/5 units studied</p></a>'%(slug,c,slug,code,title,desc)
    else: out+='<a aria-disabled="true" style="--c:var(--line);opacity:.55;pointer-events:none"><b>%s · coming soon</b><h2>%s</h2><p>%s</p></a>'%(code,title,desc)
out+='<a href="diagrams/index.html" style="--c:#e07a1f"><b>Revision</b><h2>Exam diagrams and mnemonics</h2><p>8 labelled diagrams to draw (heart, skin, eye, ear, sarcomere, neuron, Gutzeit, Soxhlet) and 21 memory tricks</p></a>'
out+='<a href="../search/index.html" style="--c:#1f5fd6"><b>Tool</b><h2>Search the notes</h2><p>Find any topic across all subjects and animations, e.g. "Soxhlet", "SA node", "EDTA"</p></a>'
out+='</div><p class="ptext" style="margin-top:14px">Progress is saved only in this browser on this device.</p></main><footer class="foot">Notes follow the B.Pharm Syllabus 2026 (NEP 2020). Practical subjects (BP107P–BP111P) are not covered here.</footer><script src="../assets/progress.js"></script></body></html>'
open(os.path.join(SITE,'sem1','index.html'),'w').write(out); print('hub ok')
