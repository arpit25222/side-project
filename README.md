# Pharma Study Lab

A side project by **Arpit Sharma**, B.Pharmacy student at Lovely Professional University (LPU).

Animated, step-by-step study plates for pharmacy subjects, plus a clinical lab report analyzer built for medical-scribing practice. Plain HTML, CSS and JavaScript: no build step and no dependencies.

## What's inside

| Section | Contents |
|---|---|
| [Semester 1 notes](sem1/) | Exam-ready notes for all six B.Pharm (NEP 2020) Semester 1 theory subjects (BP101T–BP106T), with 33 step-by-step animations and a quiz after every unit (5 random questions per set from a 12-question bank) |
| [Pharmacology](pharmacology/) | Propranolol at β1 receptors, aspirin and COX, omeprazole and the proton pump |
| [Pathophysiology](pathophysiology/) | Type 2 diabetes (insulin resistance), asthma airway narrowing, atherosclerosis |
| [Inorganic chemistry](inorganic-chemistry/) | Limit test for chloride, limit test for iron, antacid neutralisation |
| [IP Assays](ip-assays/) | Indian Pharmacopoeia 2026 assays grouped by titration type (acid–base, precipitation, complexometric, redox): sodium bicarbonate, ammonium chloride, sodium chloride, calcium gluconate, aluminium hydroxide gel, hydrogen peroxide, ferrous sulphate, copper sulphate, chlorinated lime |
| [Lab report analyzer](lab-analyzer/) | Paste a blood report: values are flagged against reference ranges, matched to ICD-10-CM finding codes, and turned into a scribe-style lab note |

Each animation has Play, Back and Next controls (arrow keys work too), an exam point, and a full step list for revision.

## Study features

- **Flashcards** on every subject page, built from the quiz banks (filter by unit, flip, shuffle).
- **Random quizzes:** 5 questions per set from a 12-question bank per unit (360 in total), shuffled options, explanations and a "New questions" button.
- **Progress tracker:** mark units as studied, best quiz score per unit, and a progress bar for each subject on the Semester 1 page (saved in your browser).
- **Practise my mistakes:** wrong answers are remembered and can be retried until you get them right.
- **Exam-style practice questions:** 2-, 5- and 10-mark questions with answer outlines for every unit (written in the exam pattern, not actual previous-year papers).
- **Search:** find any topic across notes, animations, diagrams and questions.
- **Exam diagrams and mnemonics:** 8 labelled diagrams with drawing tips and 21 memory tricks.
- **Colour keys** under every animation explaining what each colour means.

## Semester 1 notes

Each subject page has the five syllabus units, tables, worked examples and exam tips, animations for the hard concepts, and a quiz after every unit: each set shows 5 random questions from that unit's 12-question bank (360 in total), with shuffled options, instant feedback, explanations, a score and a "New questions" button.

| Code | Subject | Animations |
|---|---|---|
| BP101T | Basics of Python Programming | List indexing, loop trace, Pandas DataFrame, concentration–time plot |
| BP102T | General Pharmacy | Geometric dilution, wet granulation, suspensions, emulsion tests |
| BP103T | Healthcare Psychology and Communication Skills | Communication model, stages of change, health belief model |
| BP104T | Human Anatomy, Physiology and Pathophysiology I | Membrane transport, muscle contraction, coagulation, inflammation, heart conduction + ECG |
| BP105T | Introduction to Pharmacognosy | Drug discovery milestones, swelling index, DNA barcoding, origin of metabolites, percolation, Soxhlet extraction, steam distillation |
| BP106T | Pharmaceutical Inorganic and Analytical Chemistry | Limit tests for chloride, sulphate, iron, arsenic (Gutzeit), lead and heavy metals, modified limit tests, buffer action, titration curve, half-life |

## Lab report analyzer

- Recognises 26 common tests: CBC, glucose and HbA1c, lipids, kidney and liver function, TSH, electrolytes, vitamin D, B12, CRP and ESR.
- Uses the reference range printed on the report when there is one, otherwise standard adult ranges. Converts mmol/L, µmol/L, g/L and lakh/cumm.
- Flags possible critical values (for example potassium above 6.0 mmol/L).
- Suggests ICD-10-CM codes for abnormal findings (FY2027 code set, each code checked as valid), with a pharmacist note on common drug causes.
- Builds a copy-ready lab note and CSV.

It is a learning and portfolio tool, not a diagnostic device.

## Project structure

```
index.html                 home page
assets/site.css            shared styles
assets/anim.js             step player used by every animation
assets/quiz.js             quiz engine (random sets, mistakes practice)
assets/progress.js         progress saved in the browser
assets/flash.js            flashcards
search/index.html          site search (uses search-index.json)
sem1/diagrams/index.html   exam diagrams and mnemonics
sem1/<code>/index.html     Semester 1 subject notes (bp101t … bp106t)
pharmacology/index.html
pathophysiology/index.html
inorganic-chemistry/index.html
ip-assays/index.html       IP 2026 assays (built by src/ip_page.py from src/ip_assays.py)
lab-analyzer/index.html
```

### Adding an animation

Every plate is an inline SVG. The step player adds the classes `s1`, `s2`… to the SVG as you step forward, so:

- an element with class `on3` appears from step 3, and `off4` hides it from step 4;
- CSS such as `.s2 #my-molecule { transform: translate(120px, 40px) }` moves an element at step 2.

## Rebuilding the notes

The notes, quizzes and animation pages are generated by small Python scripts in `src/` (no dependencies beyond Python 3). Edit a subject file such as `src/bp104t.py` or `src/quizzes.py`, then run `python3 bp104t.py` inside `src/`; running `python3 gen.py` rebuilds the three animation pages `python3 hub.py` the Semester 1 index, `python3 diagrams.py` the diagrams page and `python3 search_index.py` the search index (needs beautifulsoup4).

## Run it

Open `index.html` in a browser, or publish with GitHub Pages: **Settings → Pages → Deploy from a branch → `main` / root**.

## Disclaimer

Diagrams are simplified for learning. Check details against your syllabus textbook, the Indian Pharmacopoeia and current guidelines.
