# Shared builder for Semester 1 notes pages.
import os, html, re
from gen import PLATE, svg, SITE

NAV2 = [('index.html','Home'),('sem1/index.html','Semester 1 notes'),('pharmacology/index.html','Pharmacology'),
        ('pathophysiology/index.html','Pathophysiology'),('inorganic-chemistry/index.html','Inorganic chemistry'),
        ('ip-assays/index.html','IP Assays'),('lab-analyzer/index.html','Lab analyzer'),('search/index.html','Search')]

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
    from gen import plate_html as ph
    return ph(p)

ROMAN=['I','II','III','IV','V']

def quiz_html(unit_label, qs, key, unit_n):
    import json
    data=json.dumps(qs, ensure_ascii=False).replace('</','<\\/')
    return ('<div class="quiz" data-key="%s" data-unit="%s"><h3>Quick quiz · %s</h3><p class="hint qround"></p>'
            '<script type="application/json">%s</script><div class="qlist"></div>'
            '<div class="qfoot"><p class="qs" aria-live="polite"></p>'
            '<button type="button" class="qnext" hidden>New questions →</button>'
            '<button type="button" class="qmist" hidden>Practise my mistakes</button></div></div>') % (key, unit_n, unit_label, data)

def exam_html(items):
    if not items: return ''
    out='<details class="exq"><summary>Exam-style practice questions (%d)</summary><p class="exnote">Written in the university exam pattern for practice. These are not actual previous-year papers.</p>' % len(items)
    for marks,q,ans in items:
        out+='<div class="exitem"><p><span class="mk">%d marks</span> %s</p><details><summary>Show answer outline</summary><ul>%s</ul></details></div>' % (marks,q,''.join('<li>%s</li>'%a for a in ans))
    return out+'</details>'

def slugify(t):
    t=re.sub('<[^>]+>','',t).lower()
    return re.sub('[^a-z0-9]+','-',t).strip('-')[:60]

def notes_page(slug, code, title, intro, units, plates, css='', accent='var(--pharm)', quiz=None, exam=None):
    """units: list of (unit title, hours, html). html may contain {{plate:id}} markers."""
    pmap={p['id']:p for p in plates}
    out=HEAD%(code+' '+title+' notes', html.escape(intro), '../../', ':root{--accent:%s}'%accent+css)
    out+=nav2(2,'Semester 1 notes')
    out+='<header class="head"><span class="ccode">%s · Semester 1</span><h1>%s</h1><p>%s</p></header>\n'%(code,title,intro)
    out+=('<div class="units"><a href="#flashcards">Flashcards</a>'+''.join('<a href="#unit-%d" data-key="%s:u%d">Unit %s</a>'%(i+1,slug,i+1,ROMAN[i]) for i in range(len(units)))+'</div>\n<main>\n')
    if quiz:
        out+=('<section class="flash" id="flashcards"><h2>Flashcards</h2><p>Revise the whole subject: tap the card to see the answer. Built from the quiz bank.</p>'
              '<div class="fbar"><label class="sr" for="funit-%s">Unit</label><select class="funit" id="funit-%s"><option value="all">All units</option>%s</select>'
              '<button type="button" class="fshuf">Shuffle</button></div>'
              '<div class="fcard" tabindex="0" role="button" aria-label="Flashcard, press Enter to flip"><div class="fin">'
              '<div class="ff ffront"><span class="ftag"></span><p></p><small>Tap to flip</small></div>'
              '<div class="ff fback"><small class="fq"></small><p class="fa"></p><p class="fe"></p><small>Tap to flip back</small></div></div></div>'
              '<div class="fctrl"><button type="button" class="fprev">Previous</button><button type="button" class="fflip">Flip</button><button type="button" class="fnext">Next</button></div>'
              '<p class="fcount" aria-live="polite"></p></section>\n') % (slug, slug, ''.join('<option value="%d">Unit %s</option>'%(k+1,ROMAN[k]) for k in range(len(units))))
    used=set()
    for i,(ut,hrs,body) in enumerate(units):
        def rep(m):
            used.add(m.group(1)); return '</div>'+plate_html(pmap[m.group(1)])+'<div class="txt">'
        body=body.replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>')
        seen={}
        def hid(m):
            sid='u%d-%s'%(i+1,slugify(m.group(1)))
            seen[sid]=seen.get(sid,0)+1
            if seen[sid]>1: sid+='-%d'%seen[sid]
            return '<h3 id="%s">%s</h3>'%(sid,m.group(1))
        body=re.sub(r'<h3>(.*?)</h3>',hid,body)
        body=re.sub(r'\{\{plate:([a-z0-9-]+)\}\}',rep,body)
        key='%s:u%d'%(slug,i+1)
        qz=quiz_html('Unit '+ROMAN[i],quiz[i],key,i+1) if quiz and quiz[i] else ''
        ex=exam_html(exam[i]) if exam else ''
        out+=('<section class="unit" id="unit-%d"><h2><small>Unit %s · %s</small>%s</h2><div class="txt">%s</div>%s%s'
              '<button type="button" class="studied" data-key="%s" aria-pressed="false">Mark this unit as studied</button></section>\n')%(i+1,ROMAN[i],hrs,ut,body,ex,qz,key)
    missing=set(pmap)-used
    assert not missing, missing
    out+=('</main>\n<footer class="foot">Notes by Arpit Sharma for the B.Pharm (NEP 2020) Semester 1 syllabus, %s. '
          'Written for revision: always check with your recommended textbooks and class notes. Your progress is saved only in this browser.</footer>\n'
          '<script src="../../assets/anim.js"></script>\n<script src="../../assets/progress.js"></script>\n'
          '<script src="../../assets/quiz.js"></script>\n<script src="../../assets/flash.js"></script>\n</body>\n</html>\n')%code
    d=os.path.join(SITE,'sem1',slug); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(out)
    words=len(re.sub('<[^>]+>',' ',out).split())
    print(slug,'written,',words,'words')
