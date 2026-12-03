# Pharma Study Lab

A side project by **Arpit Sharma**, B.Pharmacy student at Lovely Professional University (LPU).

Animated, step-by-step study plates for pharmacy subjects, plus a clinical lab report analyzer built for medical-scribing practice. Plain HTML, CSS and JavaScript: no build step and no dependencies.

## What's inside

| Section | Contents |
|---|---|
| [Pharmacology](pharmacology/) | Propranolol at β1 receptors, aspirin and COX, omeprazole and the proton pump |
| [Pathophysiology](pathophysiology/) | Type 2 diabetes (insulin resistance), asthma airway narrowing, atherosclerosis |
| [Inorganic chemistry](inorganic-chemistry/) | Limit test for chloride, limit test for iron, antacid neutralisation |
| [Lab report analyzer](lab-analyzer/) | Paste a blood report: values are flagged against reference ranges, matched to ICD-10-CM finding codes, and turned into a scribe-style lab note |

Each animation has Play, Back and Next controls (arrow keys work too), an exam point, and a full step list for revision.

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
pharmacology/index.html
pathophysiology/index.html
inorganic-chemistry/index.html
lab-analyzer/index.html
```

### Adding an animation

Every plate is an inline SVG. The step player adds the classes `s1`, `s2`… to the SVG as you step forward, so:

- an element with class `on3` appears from step 3, and `off4` hides it from step 4;
- CSS such as `.s2 #my-molecule { transform: translate(120px, 40px) }` moves an element at step 2.

## Run it

Open `index.html` in a browser, or publish with GitHub Pages: **Settings → Pages → Deploy from a branch → `main` / root**.

## Disclaimer

Diagrams are simplified for learning. Check details against your syllabus textbook, the Indian Pharmacopoeia and current guidelines.
