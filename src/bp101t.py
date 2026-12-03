import html, math
from notes import notes_page
from exam_qs import E101
from quizzes import Q101

def code(s):
    return '<pre class="py"><code>%s</code></pre>' % html.escape(s.strip('\n'))

ACC = 'var(--inorg)'

# ---------------------------------------------------------------- plates
vals = ['Paracetamol', 'Ibuprofen', 'Aspirin', 'Metformin', 'Atenolol', 'Omeprazole']
def cells(hl_cls):
    out = ''
    for i, v in enumerate(vals):
        x = 30 + i * 98
        out += '<g><rect class="ix c%d" x="%d" y="120" width="92" height="50" rx="6" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>' % (i, x)
        out += '<text class="lbl" x="%d" y="150" text-anchor="middle" font-size="12">%s</text>' % (x + 46, v)
        out += '<text class="lbl m" x="%d" y="104" text-anchor="middle">%d</text><text class="lbl m" x="%d" y="192" text-anchor="middle">%d</text></g>' % (x + 46, i, x + 46, i - 6)
    return out
listplate = dict(id='list-indexing', short='List indexing',
 title='Indexing and slicing a Python list',
 sub="drugs = ['Paracetamol', 'Ibuprofen', 'Aspirin', 'Metformin', 'Atenolol', 'Omeprazole']",
 steps=[
  'A list stores items in order. Positions (indexes) start at 0 from the left (numbers above), and at −1 from the right (numbers below).',
  "drugs[0] gives the first item: 'Paracetamol'.",
  "drugs[-1] gives the last item: 'Omeprazole'. Negative indexes count from the end.",
  "drugs[1:4] is a slice: it starts at index 1 and stops before index 4, giving ['Ibuprofen', 'Aspirin', 'Metformin'].",
  "drugs[::2] takes every second item from the start: ['Paracetamol', 'Aspirin', 'Atenolol'].",
  "Lists are mutable: drugs[3] = 'Glimepiride' replaces Metformin, and drugs.append('Cetirizine') adds a new item at the end."],
 key='Slice rule: list[start:stop:step] — start is included, stop is excluded. Tuples are like lists but immutable; dictionaries store key: value pairs.',
 svg=cells('') + '''
<text class="lbl m" x="30" y="60">index →</text><text class="lbl m" x="30" y="222">negative index →</text>
<g font-family="ui-monospace,monospace" font-size="18" font-weight="700" fill="var(--ink)">
<text class="on1 off2" x="30" y="290">drugs[0]  →  'Paracetamol'</text>
<text class="on2 off3" x="30" y="290">drugs[-1]  →  'Omeprazole'</text>
<text class="on3 off4" x="30" y="290">drugs[1:4]  →  3 items</text>
<text class="on4 off5" x="30" y="290">drugs[::2]  →  every 2nd item</text>
<text class="on5" x="30" y="290">drugs[3] = 'Glimepiride'</text></g>
<text class="on5" x="30" y="320" font-family="ui-monospace,monospace" font-size="15" fill="var(--mute)">drugs.append('Cetirizine')</text>
<text class="on5" x="324" y="214" font-size="12" font-weight="700" fill="var(--inorg)" text-anchor="middle">Glimepiride</text>
''')

loopplate = dict(id='loop-trace', short='Loop trace',
 title='Tracing a for loop: dose for each child',
 sub='Child dose by weight at 15 mg/kg, capped at an adult maximum of 1000 mg.',
 steps=[
  'The program has a list of weights and a function. The loop variable w will take each weight in turn.',
  'First pass: w = 12 kg. dose = 12 × 15 = 180 mg. 180 is below 1000, so it prints 180 mg.',
  'Second pass: w = 30 kg. dose = 450 mg, printed.',
  'Third pass: w = 75 kg. dose = 1125 mg, which is above the maximum, so the if statement caps it at 1000 mg.',
  'The list is finished, so the loop ends. Functions keep the formula in one place; loops repeat it; if–else handles the special case.'],
 key='for loops repeat over items; while loops repeat while a condition is true; break exits a loop early; continue skips to the next pass.',
 svg='''
<rect x="16" y="16" width="330" height="320" rx="8" fill="var(--card)" stroke="var(--line)"/>
<g font-family="ui-monospace,monospace" font-size="14" fill="var(--ink)" style="white-space:pre">
<text x="30" y="46">def child_dose(w, mg_per_kg=15):</text>
<text x="30" y="68">    dose = w * mg_per_kg</text>
<text x="30" y="90">    if dose &gt; 1000:</text>
<text x="30" y="112">        dose = 1000</text>
<text x="30" y="134">    return dose</text>
<text x="30" y="178">weights = [12, 30, 75]</text>
<text x="30" y="200">for w in weights:</text>
<text x="30" y="222">    print(w, child_dose(w), "mg")</text></g>
<rect id="lp-hl" x="22" y="186" width="318" height="20" rx="3" fill="var(--inorg)" fill-opacity=".18"/>
<rect class="on3 off4" x="22" y="76" width="318" height="42" rx="3" fill="#f08a24" fill-opacity=".22"/>
<text class="lbl m" x="370" y="40">Variables</text>
<rect x="366" y="50" width="258" height="96" rx="8" fill="var(--soft)"/>
<g font-family="ui-monospace,monospace" font-size="16" fill="var(--ink)">
<text x="380" y="82">w =</text><text x="380" y="122">dose =</text>
<text class="off1" x="450" y="82">—</text><text class="on1 off2" x="450" y="82">12</text><text class="on2 off3" x="450" y="82">30</text><text class="on3 off4" x="450" y="82">75</text><text class="on4" x="450" y="82">75 (done)</text>
<text class="off1" x="450" y="122">—</text><text class="on1 off2" x="450" y="122">180</text><text class="on2 off3" x="450" y="122">450</text><text class="on3 off4" x="450" y="122">1125 → 1000</text><text class="on4" x="450" y="122">1000</text></g>
<text class="lbl m" x="370" y="182">Output</text>
<rect x="366" y="192" width="258" height="110" rx="8" fill="#111"/>
<g font-family="ui-monospace,monospace" font-size="15" fill="#7CFC9A">
<text class="on1" x="380" y="220">12 180 mg</text><text class="on2" x="380" y="248">30 450 mg</text><text class="on3" x="380" y="276">75 1000 mg</text></g>
''')

rows = [('P01', 'Drug A', 52, 'M'), ('P02', 'Drug B', 37, 'F'), ('P03', 'Drug A', 64, 'F'), ('P04', 'Drug B', None, 'M'), ('P05', 'Drug A', 45, 'M')]
def table():
    out = ''
    heads = ['patient', 'drug', 'age', 'sex']
    for j, h in enumerate(heads):
        out += '<text class="lbl" x="%d" y="54">%s</text>' % (60 + j * 92, h)
    for i, r in enumerate(rows):
        y = 70 + i * 34
        cls = ['', 'f50', '', 'na', 'f50'][i]
        out += '<g class="pr %s"><rect x="40" y="%d" width="370" height="30" rx="4" fill="var(--card)" stroke="var(--line)"/>' % (cls, y)
        for j, v in enumerate(r):
            out += '<text x="%d" y="%d" font-family="ui-monospace,monospace" font-size="14" fill="%s">%s</text>' % (60 + j * 92, y + 20, 'var(--patho)' if v is None else 'var(--ink)', 'NaN' if v is None else v)
        out += '<text class="lbl m" x="18" y="%d">%d</text></g>' % (y + 20, i)
    return out
pandasplate = dict(id='pandas-dataframe', short='Pandas DataFrame',
 title='Inspecting, cleaning, filtering and grouping a DataFrame',
 sub='A tiny clinical study dataset loaded with pd.read_csv("study.csv").',
 steps=[
  'df = pd.read_csv("study.csv") loads the file as a DataFrame: rows are records (patients), columns are variables. The numbers on the left are the index.',
  'df.info() and df.isnull().sum() show one missing age (NaN) for patient P04. Missing values must be handled before analysis.',
  'Cleaning: df = df.dropna() removes the incomplete row (alternatively df["age"].fillna(df["age"].mean()) fills it).',
  'Filtering: df[df["age"] > 50] keeps only patients older than 50: P01 and P03.',
  'Grouping: df.groupby("drug")["age"].mean() gives the average age per drug group: Drug A 53.7, Drug B 37.0.'],
 key='Inspect first: head(), tail(), info(), describe(), shape. Then clean (dropna, fillna, drop_duplicates), filter with boolean conditions, and summarise with groupby() plus mean(), count() or sum().',
 svg=table() + '''
<g class="on1 off3"><rect x="226" y="172" width="80" height="26" rx="4" fill="none" stroke="var(--patho)" stroke-width="3"/><text class="lbl" x="430" y="190" style="fill:var(--patho)">age: 1 missing</text></g>
<g font-family="ui-monospace,monospace" font-size="15" fill="var(--ink)">
<text class="off1" x="40" y="270">df.head()</text>
<text class="on1 off2" x="40" y="270">df.isnull().sum()</text>
<text class="on2 off3" x="40" y="270">df = df.dropna()</text>
<text class="on3 off4" x="40" y="270">df[df["age"] &gt; 50]</text>
<text class="on4" x="40" y="270">df.groupby("drug")["age"].mean()</text></g>
<g class="on4"><rect x="430" y="70" width="190" height="80" rx="6" fill="var(--soft)" stroke="var(--inorg)"/>
<text x="446" y="100" font-family="ui-monospace,monospace" font-size="14" fill="var(--ink)">Drug A   53.7</text>
<text x="446" y="128" font-family="ui-monospace,monospace" font-size="14" fill="var(--ink)">Drug B   37.0</text></g>
''')

# concentration-time curves
def ct_iv(t): return 20 * math.exp(-0.173 * t)
def ct_oral(t): return 20 * 1.2 / (1.2 - 0.173) * (math.exp(-0.173 * t) - math.exp(-1.2 * t)) * 0.6
PX = lambda t: 70 + t * 23
PY = lambda c: 300 - c * 11
def curve(f):
    return 'M' + ' L'.join('%.1f,%.1f' % (PX(t / 4), PY(f(t / 4))) for t in range(0, 97))
plotplate = dict(id='matplotlib-plot', short='Plotting C–t curves',
 title='Plotting concentration–time curves with Matplotlib',
 sub='Plasma concentration after an IV bolus and an oral dose of the same drug (simulated data).',
 steps=[
  'import matplotlib.pyplot as plt, then create the time points and concentrations (from a CSV file or calculated with NumPy).',
  'plt.plot(t, c_iv, label="IV bolus") draws the IV curve: highest at time zero, then falling exponentially as the drug is eliminated.',
  'plt.plot(t, c_oral, label="Oral") adds the oral curve: it rises during absorption, reaches a peak (Cmax at Tmax), then falls.',
  'plt.xlabel("Time (h)"), plt.ylabel("Concentration (µg/mL)"), plt.title(...) and plt.legend() label the plot so it can be read.',
  'Interpretation: the oral peak is lower and later than the IV value, and the area under the oral curve (AUC) is smaller, because not all the oral dose reaches the blood (bioavailability below 100%).'],
 key='Use plt.plot for trends over time, plt.hist for distributions, plt.scatter for relationships between two variables, and plt.boxplot to compare spread between groups. Always label axes with units.',
 svg='''
<line x1="70" y1="40" x2="70" y2="300" stroke="var(--ink)" stroke-width="2"/><line x1="70" y1="300" x2="620" y2="300" stroke="var(--ink)" stroke-width="2"/>
''' + ''.join('<text class="lbl m" x="%.0f" y="320" text-anchor="middle">%d</text>' % (PX(t), t) for t in (0, 6, 12, 18, 24)) + ''.join('<text class="lbl m" x="62" y="%.0f" text-anchor="end">%d</text>' % (PY(c) + 4, c) for c in (0, 10, 20)) + '''
<g class="on3"><text class="lbl" x="300" y="346">Time (h)</text><text class="lbl" x="16" y="30">Concentration (µg/mL)</text>
<text class="lbl" x="380" y="40" style="font-size:15px">Plasma concentration vs time</text>
<rect x="470" y="60" width="140" height="56" rx="4" fill="var(--card)" stroke="var(--line)"/>
<line x1="482" y1="78" x2="506" y2="78" stroke="var(--pharm)" stroke-width="3"/><text class="lbl" x="514" y="82">IV bolus</text>
<line x1="482" y1="102" x2="506" y2="102" stroke="#f08a24" stroke-width="3"/><text class="lbl" x="514" y="106">Oral</text></g>
<path class="on1 dr" d="''' + curve(ct_iv) + '''" fill="none" stroke="var(--pharm)" stroke-width="3"/>
<path class="on2 dr" d="''' + curve(ct_oral) + '''" fill="none" stroke="#f08a24" stroke-width="3"/>
<g class="on4"><circle cx="''' + '%.0f' % PX(2.0) + '''" cy="''' + '%.0f' % PY(ct_oral(2.0)) + '''" r="5" fill="#f08a24"/><text class="lbl" x="''' + '%.0f' % (PX(2.0) + 10) + '''" y="''' + '%.0f' % (PY(ct_oral(2.0)) - 8) + '''">Cmax at Tmax</text>
<path d="''' + curve(ct_oral) + ''' L''' + '%.0f' % PX(24) + ''',300 L70,300 Z" fill="#f08a24" opacity=".12"/><text class="lbl" x="''' + '%.0f' % PX(8) + '''" y="270" style="fill:#c46a10">AUC (oral)</text></g>
''')

css = '''
svg[data-step="1"] .c0,svg[data-step="2"] .c5,svg[data-step="3"] .c1,svg[data-step="3"] .c2,svg[data-step="3"] .c3,svg[data-step="4"] .c0,svg[data-step="4"] .c2,svg[data-step="4"] .c4,svg[data-step="5"] .c3{fill:#e3f4f4;stroke:var(--inorg)}
#lp-hl{transform:none}
.s1 #lp-hl{transform:translateY(22px)}.s4 #lp-hl{transform:none;opacity:.06}
.stage svg.s2 .na{opacity:.15}
svg[data-step="3"] .f50{opacity:.15}
.dr{stroke-dasharray:900;stroke-dashoffset:900;transition:stroke-dashoffset 2s ease,opacity .3s}
.stage svg.s1 .dr.on1,.stage svg.s2 .dr.on2{stroke-dashoffset:0}
'''

U1 = '''
<h3>Why Python for pharmaceutical sciences?</h3>
<p>Python is a free, readable, general-purpose programming language with powerful libraries for data analysis (NumPy, Pandas), plotting (Matplotlib), statistics (SciPy) and machine learning. Pharmacists and scientists use it for dose calculations, pharmacokinetic analysis, clinical trial and adverse drug reaction (ADR) data, dissolution profiles and automating reports.</p>

<h3>Installing Python and an IDE</h3>
<ul><li>Download Python 3 from python.org (tick "Add Python to PATH" on Windows), or install the <b>Anaconda</b> distribution, which bundles Python, Jupyter, NumPy, Pandas and Matplotlib.</li>
<li><b>IDEs</b> (integrated development environments): <b>Jupyter Notebook</b> (code, output, charts and notes in cells; ideal for data analysis), <b>PyCharm</b> (full-featured IDE for larger projects), <b>VS Code</b> (lightweight editor with Python extension). Google Colab runs notebooks in the browser with nothing to install.</li></ul>
<p><b>Advantages of IDEs over plain text editors:</b> syntax highlighting, auto-completion, instant error checking, built-in run and debug tools (breakpoints, variable inspection), integrated terminal, project and package management, and inline display of plots and tables (Jupyter).</p>

<h3>Variables and data types</h3>
<p>A <b>variable</b> is a name that refers to a value. Python creates it on assignment; no type declaration is needed.</p>
''' + code('''
drug_name = "Paracetamol"   # str  (string)
dose_mg = 500               # int  (integer)
weight_kg = 62.5            # float (decimal number)
is_otc = True               # bool (True or False)
print(type(dose_mg))        # <class 'int'>
''') + '''
<p><b>Type casting</b> converts between types: <code>int("10")</code> → 10, <code>float("2.5")</code> → 2.5, <code>str(500)</code> → "500", <code>int(7.9)</code> → 7 (truncates).</p>
<h3>Operators</h3>
<table><tr><th>Type</th><th>Operators</th><th>Example</th></tr>
<tr><td>Arithmetic</td><td>+  −  *  /  //  %  **</td><td>7 / 2 = 3.5; 7 // 2 = 3; 7 % 2 = 1; 2 ** 3 = 8</td></tr>
<tr><td>Comparison</td><td>==  !=  &gt;  &lt;  &gt;=  &lt;=</td><td>dose &gt; 1000 gives True or False</td></tr>
<tr><td>Logical</td><td>and  or  not</td><td>age &gt;= 18 and weight &gt; 50</td></tr>
<tr><td>Assignment</td><td>=  +=  −=  *=</td><td>total += dose</td></tr></table>
<h3>Input and output</h3>
''' + code('''
name = input("Patient name: ")          # input() always returns a string
weight = float(input("Weight (kg): "))  # convert to a number
print("Patient:", name)
print(f"Dose for {name}: {weight * 15:.1f} mg")   # f-string with 1 decimal place
''') + '''
<h3>String operations</h3>
''' + code('''
drug = "  Amoxicillin Trihydrate "
drug.strip()          # 'Amoxicillin Trihydrate' (removes spaces)
drug.strip().upper()  # 'AMOXICILLIN TRIHYDRATE'
drug.strip().lower()  # 'amoxicillin trihydrate'
len("Aspirin")        # 7
"Aspirin"[0:3]        # 'Asp'  (slicing)
"Aspirin" + " 75 mg"  # concatenation
"Tab. Aspirin".replace("Tab.", "Tablet")
"para,ibu,aspirin".split(",")   # ['para', 'ibu', 'aspirin']
"cillin" in "Amoxicillin"       # True
''') + '''
<h3>Libraries</h3>
<p>A <b>library</b> (package or module) is reusable code. <b>Standard libraries</b> come with Python (math, statistics, random, datetime, csv, os). <b>Third-party libraries</b> are installed separately (numpy, pandas, matplotlib, scipy, seaborn).</p>
''' + code('''
# in a terminal or Anaconda Prompt (in Jupyter, prefix with !)
pip install pandas
pip uninstall pandas
pip list                       # see installed packages

# in Python
import math
import numpy as np             # common short alias
from statistics import mean
print(math.sqrt(16), mean([4, 6, 8]))
''')

U2 = '''
<h3>Conditional statements</h3>
''' + code('''
bmi = 27.4
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"
print(category)          # Overweight
''') + '''
<p>Indentation (4 spaces) defines the block. <b>Nested conditions</b> put one if inside another:</p>
''' + code('''
if age < 12:
    if weight < 20:
        print("Use paediatric drops")
    else:
        print("Use paediatric syrup")
''') + '''
<h3>Loops</h3>
''' + code('''
# for loop: repeat for each item
for drug in ["Paracetamol", "Ibuprofen", "Aspirin"]:
    print(drug)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print("Day", i)

# while loop: repeat while a condition is true
conc = 100.0              # mg/L
hours = 0
while conc > 25:          # half-life 4 h: halve every 4 hours
    conc = conc / 2
    hours += 4
print(hours, "hours to fall below 25 mg/L")   # 8 hours
''') + '''
<h3>break and continue</h3>
''' + code('''
readings = [118, 122, 0, 135, 190, 128]
for bp in readings:
    if bp == 0:
        continue          # skip an invalid reading
    if bp >= 180:
        print("Hypertensive crisis reading:", bp)
        break             # stop checking
    print("OK:", bp)
''') + '''
{{plate:loop-trace}}
<h3>Functions</h3>
<p>A <b>function</b> is a named, reusable block of code. It can take <b>arguments</b> and <b>return</b> a value.</p>
''' + code('''
def bmi(weight_kg, height_m):
    """Return body mass index rounded to 1 decimal place."""
    return round(weight_kg / height_m ** 2, 1)

def youngs_dose(adult_dose_mg, age_years):
    """Child dose by Young's rule (ages 1-12)."""
    return adult_dose_mg * age_years / (age_years + 12)

print(bmi(70, 1.75))                         # 22.9
print(round(youngs_dose(500, 6), 1))          # 166.7
print(youngs_dose(age_years=6, adult_dose_mg=500))   # keyword arguments
''') + '''
<h3>A modular pharmaceutical program</h3>
''' + code('''
def get_float(prompt):
    return float(input(prompt))

def dose_by_weight(weight_kg, mg_per_kg, max_mg):
    dose = weight_kg * mg_per_kg
    return min(dose, max_mg)

def main():
    w = get_float("Weight (kg): ")
    h = get_float("Height (m): ")
    print("BMI:", bmi(w, h))
    print("Paracetamol dose:", dose_by_weight(w, 15, 1000), "mg")

main()
''') + '''
<p>Splitting a program into small functions makes it easier to read, test and reuse.</p>
'''

U3 = '''
<h3>Lists, tuples and dictionaries</h3>
<table><tr><th>Structure</th><th>Syntax</th><th>Ordered</th><th>Changeable</th><th>Use</th></tr>
<tr><td>List</td><td>[1, 2, 3]</td><td>Yes</td><td>Yes (mutable)</td><td>Collection of items that may change</td></tr>
<tr><td>Tuple</td><td>(1, 2, 3)</td><td>Yes</td><td>No (immutable)</td><td>Fixed data, e.g. (name, strength)</td></tr>
<tr><td>Dictionary</td><td>{"key": value}</td><td>Insertion order kept</td><td>Yes</td><td>Look-up by key, e.g. drug → dose</td></tr></table>
{{plate:list-indexing}}
''' + code('''
doses = [500, 250, 125]
doses.append(1000)        # add at end
doses.insert(0, 650)      # add at position 0
doses.remove(250)         # remove a value
doses.sort()              # [125, 500, 650, 1000]
len(doses), max(doses), sum(doses)

strengths = ("Paracetamol", 500, "mg")   # tuple
name, amount, unit = strengths            # unpacking

stock = {"Paracetamol": 120, "Ibuprofen": 80}
stock["Aspirin"] = 50          # add a key
stock["Ibuprofen"] -= 10       # update
print(stock.get("Cetirizine", 0))   # 0 if missing
for drug, qty in stock.items():
    print(drug, qty)
''') + '''
<h3>NumPy arrays</h3>
<p>NumPy arrays hold numbers of one type and allow fast, element-wise maths without loops.</p>
''' + code('''
import numpy as np
t = np.array([0, 1, 2, 4, 8])          # hours
conc = np.array([20.0, 16.8, 14.1, 10.0, 5.0])
print(conc * 1000)          # convert mg/mL to µg/mL for every element
print(conc.mean(), conc.max(), conc.std())
print(np.log(conc))         # natural log of each value
grid = np.zeros((3, 4))     # 3 x 4 array of zeros
times = np.arange(0, 24, 2) # 0, 2, 4 ... 22
''') + '''
<h3>Reading and writing CSV files</h3>
<p>A <b>CSV</b> (comma-separated values) file stores a table as plain text: one record per line, fields separated by commas, the first line usually being column headers.</p>
''' + code('''
import csv
with open("stock.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["drug", "quantity"])
    writer.writerow(["Paracetamol", 120])

with open("stock.csv") as f:
    for row in csv.DictReader(f):
        print(row["drug"], int(row["quantity"]))
''') + '''
<h3>Structured healthcare datasets</h3>
<p>Healthcare data is usually <b>tabular</b>: each row is one record (a patient, a sample, an ADR report) and each column is one variable (age, sex, drug, dose, outcome). Good datasets have consistent units, coded categories, a unique ID for each record, and clearly marked missing values. Patient data must be <b>anonymised</b> and used ethically. Public sources: Kaggle, data.gov.in, WHO, clinical trial registries (ctri.nic.in, clinicaltrials.gov).</p>
''' + code('''
import csv
patients = list(csv.DictReader(open("patients.csv")))
over_60 = [p for p in patients if int(p["age"]) > 60]
print(len(patients), "records,", len(over_60), "over 60")
''')

U4 = '''
<h3>Pandas: Series and DataFrame</h3>
<p><b>Pandas</b> is the main Python library for tables. A <b>Series</b> is one labelled column; a <b>DataFrame</b> is a table of rows and columns (like a spreadsheet).</p>
''' + code('''
import pandas as pd
s = pd.Series([52, 37, 64], index=["P01", "P02", "P03"], name="age")
df = pd.DataFrame({"drug": ["A", "B", "A"], "age": [52, 37, 64]})

pk = pd.read_csv("pk_study.csv")          # e.g. time, concentration per subject
adr = pd.read_excel("adr_reports.xlsx")   # needs the openpyxl package
''') + '''
<h3>Inspecting a dataset</h3>
<table><tr><th>Function</th><th>Shows</th></tr>
<tr><td>df.head(n) / df.tail(n)</td><td>First / last n rows (default 5)</td></tr>
<tr><td>df.info()</td><td>Column names, data types, non-null counts, memory</td></tr>
<tr><td>df.describe()</td><td>Count, mean, std, min, quartiles, max of numeric columns</td></tr>
<tr><td>df.shape, df.columns, df.dtypes</td><td>Rows × columns, column names, types</td></tr>
<tr><td>df["drug"].value_counts()</td><td>Frequency of each category</td></tr></table>
{{plate:pandas-dataframe}}
<h3>Cleaning data and handling missing values</h3>
''' + code('''
df.isnull().sum()                          # missing values per column
df = df.dropna()                           # drop rows with any missing value
df["age"] = df["age"].fillna(df["age"].median())   # or fill them
df = df.drop_duplicates()
df["drug"] = df["drug"].str.strip().str.title()     # tidy text
df = df.rename(columns={"conc": "concentration"})
df["age"] = df["age"].astype(int)
''') + '''
<h3>Filtering and selecting</h3>
''' + code('''
df["age"]                          # one column (Series)
df[["drug", "age"]]                # several columns
df[df["age"] > 50]                 # rows meeting a condition
df[(df["drug"] == "A") & (df["sex"] == "F")]   # use & and |, with brackets
df.loc[df["age"] > 50, ["patient", "drug"]]     # rows + columns by label
df.iloc[0:3]                       # rows by position
''') + '''
<h3>Grouping and aggregation</h3>
''' + code('''
df.groupby("drug")["age"].mean()
adr.groupby("drug")["report_id"].count().sort_values(ascending=False)
pk.groupby("time")["concentration"].agg(["mean", "std"])   # mean curve across subjects
''')

U5 = '''
<h3>Matplotlib basics</h3>
<p><b>Matplotlib</b> is Python's standard plotting library; <code>matplotlib.pyplot</code> (imported as <code>plt</code>) gives simple commands for common charts.</p>
<table><tr><th>Plot</th><th>Function</th><th>Use</th></tr>
<tr><td>Line plot</td><td>plt.plot(x, y)</td><td>Trends over time: concentration–time curves, dissolution profiles</td></tr>
<tr><td>Histogram</td><td>plt.hist(data, bins=10)</td><td>Distribution of one variable: tablet weights, patient ages</td></tr>
<tr><td>Scatter plot</td><td>plt.scatter(x, y)</td><td>Relationship between two variables: dose vs response</td></tr>
<tr><td>Box plot</td><td>plt.boxplot([g1, g2])</td><td>Median, spread and outliers across groups</td></tr>
<tr><td>Bar chart</td><td>plt.bar(categories, values)</td><td>Comparing categories: ADR reports per drug</td></tr></table>
{{plate:matplotlib-plot}}
<h3>Concentration–time curves: oral vs IV</h3>
''' + code('''
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 24, 97)                 # hours
k, ka, C0 = 0.173, 1.2, 20                 # elimination, absorption rate; IV C0 (µg/mL)
c_iv = C0 * np.exp(-k * t)
c_oral = 0.6 * C0 * ka / (ka - k) * (np.exp(-k * t) - np.exp(-ka * t))

plt.plot(t, c_iv, label="IV bolus")
plt.plot(t, c_oral, label="Oral")
plt.xlabel("Time (h)")
plt.ylabel("Plasma concentration (µg/mL)")
plt.title("Concentration–time profile")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
''') + '''
<h3>ADR reporting rates across drugs</h3>
''' + code('''
import pandas as pd
adr = pd.read_csv("adr_reports.csv")
counts = adr["drug"].value_counts().head(10)
plt.bar(counts.index, counts.values, color="tab:red")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Number of ADR reports")
plt.title("Top 10 drugs by ADR reports")
plt.tight_layout()
plt.show()
''') + '''
<h3>Dissolution profiles</h3>
''' + code('''
time = [0, 5, 10, 15, 30, 45, 60]          # minutes
test = [0, 28, 52, 70, 88, 94, 97]         # % drug dissolved
reference = [0, 32, 58, 74, 90, 96, 98]
plt.plot(time, test, "o-", label="Test product")
plt.plot(time, reference, "s--", label="Reference product")
plt.axhline(85, color="grey", linestyle=":", label="85% dissolved")
plt.xlabel("Time (min)"); plt.ylabel("% dissolved"); plt.legend(); plt.show()
''') + '''
<h3>Scientific interpretation of plots</h3>
<ul><li><b>Concentration–time curve:</b> read Cmax (peak concentration), Tmax (time to peak) and the shape of the fall (elimination). The area under the curve (AUC) measures total exposure; comparing oral and IV AUC gives bioavailability (F = AUC oral / AUC IV for equal doses). A semi-log plot of an IV curve is a straight line whose slope gives the elimination rate constant.</li>
<li><b>Dissolution profile:</b> compare how fast each product reaches 85% dissolved; similar curves suggest similar release (formally checked with the similarity factor f2).</li>
<li><b>Bar chart of ADR reports:</b> more reports may reflect more use, not more risk; compare rates (reports per prescriptions) before drawing conclusions.</li>
<li>Always check axis labels, units, scale (linear or log), sample size and outliers before interpreting.</li></ul>
'''

notes_page('bp101t', 'BP101T', 'Basics of Python Programming for Pharmaceutical Sciences',
 'Exam-ready notes for all five units with runnable code examples, plus animations of list indexing, a loop trace, Pandas data handling and concentration–time plotting.',
 [('Introduction to Python programming', '6 hours', U1),
  ('Control structures and functions', '6 hours', U2),
  ('Data structures and file handling', '6 hours', U3),
  ('Data handling with Pandas', '6 hours', U4),
  ('Data visualisation with Matplotlib', '6 hours', U5)],
 [listplate, loopplate, pandasplate, plotplate], css, accent=ACC, quiz=Q101, exam=E101)
