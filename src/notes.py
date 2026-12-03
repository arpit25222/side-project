# Shared builder for Semester 1 notes pages.
import os, html, re
from gen import PLATE, svg, SITE

NAV2 = [('index.html','Home'),('sem1/index.html','Semester 1 notes'),('pharmacology/index.html','Pharmacology'),
        ('pathophysiology/index.html','Pathophysiology'),('inorganic-chemistry/index.html','Inorganic chemistry'),
        ('lab-analyzer/index.html','Lab analyzer')]

def nav2(depth, current):
    pre='../'*depth
    links=''.join('<a href="%s%s"%s>%s</a>'%(pre,h,' aria-current="page"' if l==current else '',l) for h,l in NAV2[1:])
    return '<nav class="nav"><a class="home" href="%sindex.html">Pharma Study Lab</a>%s</nav>'%(pre,links)

HEAD='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,800&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%sassets/site.css">
<style>%s</style>
</head>
<body>
'''

def plate_html(p):
    return (PLATE.replace('%%ID%%',p['id']).replace('%%TITLE%%',p['title']).replace('%%SUB%%',p['sub'])
            .replace('%%SVG%%',svg(p['svg'],p['title'])).replace('%%KEY%%',p['key'])
            .replace('%%STEPS%%',''.join('<li>%s</li>'%s for s in p['steps'])))

ROMAN=['I','II','III','IV','V']

def quiz_html(unit_label, qs, seed):
    import random, html as H
    r=random.Random(seed)
    out='<div class="quiz"><h3>Quick quiz · %s</h3><p class="hint">Tap an answer to check it.</p>'%unit_label
    for n,(q,opts,exp) in enumerate(qs,1):
        o=[(t,1 if i==0 else 0) for i,t in enumerate(opts)]; r.shuffle(o)
        out+='<div class="qn"><p class="qq">%d. %s</p><div class="opts">%s</div><p class="qe" hidden><b>.</b>%s</p></div>'%(
            n,q,''.join('<button type="button" data-c="%d">%s</button>'%(c,t) for t,c in o),exp)
    return out+'<div class="qfoot"><p class="qs" aria-live="polite"></p><button type="button" class="qreset">Try again</button></div></div>'

def notes_page(slug, code, title, intro, units, plates, css='', accent='var(--pharm)', quiz=None):
    """units: list of (unit title, hours, html). html may contain {{plate:id}} markers."""
    pmap={p['id']:p for p in plates}
    out=HEAD%(code+' '+title+' notes', html.escape(intro), '../../', ':root{--accent:%s}'%accent+css)
    out+=nav2(2,'Semester 1 notes')
    out+='<header class="head"><span class="ccode">%s · Semester 1</span><h1>%s</h1><p>%s</p></header>\n'%(code,title,intro)
    out+='<div class="units">'+''.join('<a href="#unit-%d">Unit %s</a>'%(i+1,ROMAN[i]) for i in range(len(units)))+'</div>\n<main>\n'
    used=set()
    for i,(ut,hrs,body) in enumerate(units):
        def rep(m):
            used.add(m.group(1)); return '</div>'+plate_html(pmap[m.group(1)])+'<div class="txt">'
        body=body.replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>')
        body=re.sub(r'\{\{plate:([a-z0-9-]+)\}\}',rep,body)
        qz=quiz_html('Unit '+ROMAN[i],quiz[i],slug+str(i)) if quiz and quiz[i] else ''
        out+='<section class="unit" id="unit-%d"><h2><small>Unit %s · %s</small>%s</h2><div class="txt">%s</div>%s</section>\n'%(i+1,ROMAN[i],hrs,ut,body,qz)
    missing=set(pmap)-used
    assert not missing, missing
    out+=('</main>\n<footer class="foot">Notes by Arpit Sharma for the B.Pharm (NEP 2020) Semester 1 syllabus, %s. '
          'Written for revision: always check with your recommended textbooks and class notes.</footer>\n'
          '<script src="../../assets/anim.js"></script>\n<script src="../../assets/quiz.js"></script>\n</body>\n</html>\n')%code
    d=os.path.join(SITE,'sem1',slug); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(out)
    words=len(re.sub('<[^>]+>',' ',out).split())
    print(slug,'written,',words,'words')
