from notes import notes_page
from exam_qs import E103
from quizzes import Q103

P = '#8a4fae'

def node(x, y, w, t, cls, sub=''):
    s = '<g class="%s"><rect x="%d" y="%d" width="%d" height="52" rx="8" fill="var(--card)" stroke="%s" stroke-width="2"/><text class="lbl" x="%d" y="%d" text-anchor="middle">%s</text>' % (cls, x, y, w, P, x + w // 2, y + (24 if sub else 31), t)
    if sub: s += '<text class="lbl m" x="%d" y="%d" text-anchor="middle">%s</text>' % (x + w // 2, y + 42, sub)
    return s + '</g>'
def arr(x1, y1, x2, y2, cls, col='var(--mute)'):
    return '<g class="%s"><line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/><circle cx="%d" cy="%d" r="4" fill="%s"/></g>' % (cls, x1, y1, x2, y2, col, x2, y2, col)

comm = dict(id='communication-model', short='Communication model',
 title='The communication process in healthcare',
 sub='A pharmacist explaining a new inhaler to a patient.',
 steps=[
  'Sender: the pharmacist has a message — how to use the inhaler correctly.',
  'Encoding: the idea is put into words, demonstration and gestures the patient can understand (plain language, not jargon).',
  'Channel: the message travels face to face (verbal and non-verbal), with a leaflet and a demonstration device as extra channels.',
  'Decoding and receiver: the patient interprets the message using their own knowledge, language and feelings.',
  'Noise (barriers) can distort it at any point: a busy, noisy counter, language differences, anxiety, low health literacy, hearing loss.',
  'Feedback closes the loop: the patient demonstrates the technique back (teach-back), so the pharmacist can check understanding and correct errors.'],
 key='Communication is a two-way process: sender → encoding → channel → decoding → receiver → feedback, with noise at every stage. Teach-back is the simplest check that the message was understood.',
 svg=node(20, 60, 130, 'Sender', 'on0', 'pharmacist') + arr(150, 86, 190, 86, 'on1') + node(190, 60, 120, 'Encoding', 'on1', 'words, demo') +
  arr(310, 86, 350, 86, 'on2') + node(350, 60, 110, 'Channel', 'on2', 'face to face') + arr(460, 86, 490, 86, 'on3') + node(490, 60, 130, 'Decoding', 'on3', 'patient interprets') +
  node(490, 170, 130, 'Receiver', 'on3', 'patient') + arr(555, 112, 555, 170, 'on3') +
  '<g class="on4">' + ''.join('<path d="M%d %d l10 -10 l10 10 l10 -10 l10 10" fill="none" stroke="var(--patho)" stroke-width="2"/>' % (x, y) for x, y in ((210, 140), (360, 140), (440, 150))) +
  '<text class="lbl" x="200" y="176" style="fill:var(--patho)">Noise: busy counter, jargon, language,</text><text class="lbl" x="200" y="194" style="fill:var(--patho)">anxiety, low health literacy</text></g>' +
  '<g class="on5"><path d="M555 222 C 555 320, 85 320, 85 112" fill="none" stroke="#2f8f4e" stroke-width="3" stroke-dasharray="6 5"/><circle cx="85" cy="112" r="5" fill="#2f8f4e"/>' +
  '<text class="lbl" x="230" y="336" style="fill:#2f8f4e">Feedback: teach-back demonstration</text></g>')

ttm = dict(id='ttm', short='Stages of change (TTM)',
 title='Transtheoretical model: stages of change',
 sub='A patient with diabetes who needs to start regular exercise and take medicines regularly.',
 steps=[
  'Precontemplation: not thinking of changing in the next 6 months ("I feel fine, why bother?"). Raise awareness gently; give information without pressure.',
  'Contemplation: aware of the problem and thinking of change within 6 months, but ambivalent. Discuss pros and cons; motivational interviewing helps.',
  'Preparation: intends to act soon (within a month) and takes small steps, such as buying walking shoes. Help set a concrete plan.',
  'Action: has changed behaviour for less than 6 months — walking daily and taking metformin as prescribed. Give support and praise; plan for obstacles.',
  'Maintenance: change sustained for more than 6 months. Prevent relapse by building habits and support.',
  'Relapse is common and normal: the person may slip back to an earlier stage and cycle through again. Treat it as learning, not failure.'],
 key='TTM (Prochaska and DiClemente) matches the intervention to the stage. CBT works on thoughts and behaviours and is used alongside it to improve adherence and lifestyle change.',
 svg=''.join(node(20 + i * 122, 140, 112, t, 'on%d' % i if i else 'on0') for i, t in enumerate(['Precontemplation', 'Contemplation', 'Preparation', 'Action', 'Maintenance'])) +
  ''.join(arr(132 + i * 122, 166, 142 + i * 122, 166, 'on%d' % (i + 1)) for i in range(4)) +
  ''.join('<rect class="tt%d" x="%d" y="136" width="120" height="60" rx="10" fill="none" stroke="%s" stroke-width="4"/>' % (i, 16 + i * 122, P) for i in range(5)) +
  '<g class="on5"><path d="M570 196 C 570 300, 140 300, 140 200" fill="none" stroke="var(--patho)" stroke-width="3" stroke-dasharray="6 5"/><circle cx="140" cy="200" r="5" fill="var(--patho)"/>' +
  '<text class="lbl" x="250" y="300" style="fill:var(--patho)">Relapse → re-enter the cycle</text></g>' +
  '<text class="lbl m" x="20" y="100">not ready</text><text class="lbl m" x="540" y="100">change lasting</text><line x1="90" y1="96" x2="530" y2="96" stroke="var(--line)" stroke-width="2"/>')

hbm = dict(id='health-belief-model', short='Health belief model',
 title='Health belief model',
 sub='Will a person with high blood pressure take their tablets every day?',
 steps=[
  'Perceived susceptibility: "Am I at risk?" The person must believe that high BP could lead to a stroke or heart attack in their case.',
  'Perceived severity: "How serious would it be?" Understanding that a stroke can cause disability or death increases the perceived threat.',
  'Perceived benefits: "Will the tablets actually help?" Belief that treatment lowers the risk.',
  'Perceived barriers: cost, side effects, forgetting, stigma, or "I feel fine". Barriers must feel smaller than the benefits.',
  'Cues to action (a relative\'s stroke, a pharmacist\'s reminder, an SMS alert) and self-efficacy (confidence "I can do this") trigger the behaviour: taking the tablets regularly.'],
 key='Health behaviour is likely when perceived threat (susceptibility + severity) is high, benefits outweigh barriers, there is a cue to action, and the person feels capable (self-efficacy).',
 svg=node(20, 30, 200, 'Perceived susceptibility', 'on0') + node(20, 100, 200, 'Perceived severity', 'on1') +
  arr(220, 56, 270, 100, 'on1') + arr(220, 126, 270, 126, 'on1') + node(270, 100, 140, 'Perceived threat', 'on1') +
  node(20, 190, 200, 'Perceived benefits', 'on2') + node(20, 260, 200, 'Perceived barriers', 'on3') +
  arr(220, 216, 270, 230, 'on2') + arr(220, 286, 270, 240, 'on3') + node(270, 210, 140, 'Benefits − barriers', 'on3') +
  node(440, 30, 180, 'Cues to action', 'on4') + node(440, 290, 180, 'Self-efficacy', 'on4') +
  arr(410, 126, 450, 160, 'on4') + arr(410, 236, 450, 200, 'on4') + arr(530, 82, 530, 150, 'on4') + arr(530, 290, 530, 214, 'on4') +
  '<g class="on4"><rect x="440" y="150" width="180" height="64" rx="10" fill="%s"/><text x="530" y="178" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">Health behaviour</text><text x="530" y="198" text-anchor="middle" font-size="13" fill="#fff">takes tablets daily</text></g>' % P)

css = '''
.tt0,.tt1,.tt2,.tt3,.tt4{opacity:0}
svg[data-step="0"] .tt0,svg[data-step="1"] .tt1,svg[data-step="2"] .tt2,svg[data-step="3"] .tt3,svg[data-step="4"] .tt4{opacity:1}
'''

U1 = '''
<h3>Psychology in healthcare</h3>
<div class="def"><b>Definition</b>Psychology is the scientific study of mind and behaviour: how people think, feel, perceive, learn and act.</div>
<p><b>Scope and relevance in health sciences:</b> understanding how patients perceive illness and symptoms, why they do or do not follow treatment (adherence), how stress affects health, how to communicate effectively, how to support behaviour change (smoking, diet, exercise), and how to look after the mental health of patients and of healthcare workers themselves.</p>
<table><tr><th>Branch</th><th>Focus</th><th>Healthcare relevance</th></tr>
<tr><td>Clinical psychology</td><td>Assessment and treatment of mental disorders</td><td>Depression, anxiety, psychotherapy, psychological testing</td></tr>
<tr><td>Health psychology</td><td>How psychological, behavioural and social factors affect health and illness</td><td>Adherence, coping with chronic disease, health promotion</td></tr>
<tr><td>Behavioural psychology</td><td>Observable behaviour and how it is learned</td><td>Habit change, reinforcement in adherence programmes</td></tr>
<tr><td>Developmental psychology</td><td>Changes across the lifespan</td><td>Communicating with children, adolescents and the elderly</td></tr></table>

<h3>Sensation, perception and attention in clinical assessment</h3>
<ul><li><b>Sensation:</b> detection of stimuli by sense organs (pain, light, sound).</li>
<li><b>Perception:</b> the brain's organisation and interpretation of sensations; shaped by past experience, expectations, culture and emotion. Two patients with the same injury may perceive pain very differently.</li>
<li><b>Attention:</b> focusing on some information while ignoring the rest; limited and easily disturbed by anxiety, pain or distractions. Patients may remember only a small part of what they are told in a consultation, so key instructions should be few, clear and repeated in writing.</li></ul>
<p>In clinical assessment these explain the use of pain scales, checking hearing and vision, and making sure the patient is attentive before giving important information.</p>

<h3>Learning and memory: reinforcement in health behaviour change</h3>
<ul><li><b>Classical conditioning</b> (Pavlov): learning by association; e.g. anticipatory nausea before chemotherapy when the patient sees the hospital.</li>
<li><b>Operant conditioning</b> (Skinner): behaviour is shaped by its consequences. <b>Positive reinforcement</b> (adding a reward) and <b>negative reinforcement</b> (removing something unpleasant) increase a behaviour; <b>punishment</b> decreases it. Example: praising a patient for good glucose readings, or reward schemes in smoking cessation.</li>
<li><b>Observational (social) learning</b> (Bandura): learning by watching models; e.g. peer educators demonstrating inhaler technique.</li>
<li><b>Memory</b> has three stages: encoding, storage and retrieval; short-term memory holds only a few items. Simple language, chunking, written instructions, pictograms and teach-back improve recall.</li></ul>

<h3>Emotion and motivation</h3>
<table><tr><th>Theory of emotion</th><th>Idea</th></tr>
<tr><td>James–Lange</td><td>Bodily change comes first; we feel afraid because we notice our heart racing</td></tr>
<tr><td>Cannon–Bard</td><td>Bodily change and emotion happen at the same time, triggered by the thalamus</td></tr>
<tr><td>Schachter–Singer (two-factor)</td><td>Emotion = physiological arousal + the cognitive label we give it</td></tr></table>
<table><tr><th>Theory of motivation</th><th>Idea</th></tr>
<tr><td>Maslow's hierarchy of needs</td><td>Physiological → safety → love and belonging → esteem → self-actualisation; basic needs (pain, hunger, safety) must be met before patients can focus on higher goals</td></tr>
<tr><td>Drive-reduction theory</td><td>Biological needs create drives (hunger, thirst) that motivate behaviour to restore balance</td></tr>
<tr><td>Intrinsic vs extrinsic motivation</td><td>Doing something because it is satisfying in itself vs for external rewards; intrinsic motivation lasts longer</td></tr></table>
<p><b>Implications in health:</b> fear and anxiety can delay seeking care or reduce understanding; very high fear messages can backfire; motivation must be personal and realistic for lifestyle changes to last.</p>
'''

U2 = '''
<h3>Human developmental stages and healthcare needs</h3>
<table><tr><th>Stage</th><th>Key features (Erikson's psychosocial task)</th><th>Healthcare needs and communication</th></tr>
<tr><td>Infancy (0–1 year)</td><td>Trust vs mistrust; total dependence</td><td>Communicate through parents; immunisation, nutrition, accurate weight-based dosing</td></tr>
<tr><td>Early childhood (1–6 years)</td><td>Autonomy, initiative; fear of separation and pain</td><td>Simple words, play, keep parents present, palatable liquid dosage forms</td></tr>
<tr><td>School age (6–12 years)</td><td>Industry vs inferiority</td><td>Explain simply and honestly; involve the child in decisions</td></tr>
<tr><td>Adolescence (12–18 years)</td><td>Identity vs role confusion; peer influence, body image</td><td>Privacy and confidentiality; respect; discuss risk behaviours non-judgementally</td></tr>
<tr><td>Adulthood</td><td>Intimacy, generativity; work and family stress</td><td>Shared decision-making; lifestyle diseases; time constraints</td></tr>
<tr><td>Old age</td><td>Integrity vs despair; sensory and memory decline, multiple diseases</td><td>Speak clearly, large print, simplify regimens, check for polypharmacy, involve caregivers</td></tr></table>

<h3>Personality theories and patient interaction styles</h3>
<ul><li><b>Trait theory (Big Five, "OCEAN"):</b> openness, conscientiousness, extraversion, agreeableness, neuroticism. Conscientious patients tend to adhere better; high neuroticism is linked with more anxiety about symptoms.</li>
<li><b>Type A and Type B:</b> Type A are competitive, impatient and hostile (linked with stress and heart disease); Type B are relaxed and easy-going.</li>
<li><b>Psychoanalytic theory</b> (Freud): id, ego and superego; defence mechanisms such as denial ("it can't be cancer") and displacement (anger at staff).</li>
<li><b>Humanistic theory</b> (Rogers, Maslow): self-concept and growth; a respectful, non-judgemental attitude supports patients.</li></ul>
<p><b>Patient interaction styles:</b> the anxious patient (needs reassurance and clear information), the demanding or angry patient (stay calm, listen, acknowledge feelings), the passive patient (encourage questions), the information-seeking patient (give evidence and resources), the denying patient (be patient, give information gradually).</p>

<h3>Psychological factors in illness perception and recovery</h3>
<p>Patients form <b>illness representations</b>: identity (what it is), cause, timeline, consequences and control or cure. Recovery and adherence are affected by beliefs about the illness and the medicine, mood (depression slows recovery), stress (raises cortisol and lowers immunity), optimism and hope, sense of control, social support, and the relationship with healthcare providers. The <b>placebo effect</b> (benefit from expectation) and the <b>nocebo effect</b> (side effects from negative expectation) show how strongly beliefs influence outcomes.</p>

<h3>Common psychological disorders in healthcare</h3>
<table><tr><th>Disorder</th><th>Main features</th><th>Healthcare relevance</th></tr>
<tr><td>Anxiety disorders</td><td>Excessive worry, fear, restlessness, palpitations, sweating, sleep problems; includes generalised anxiety disorder and panic disorder</td><td>Common in hospital patients; can mimic physical disease; treated with CBT and medicines such as SSRIs</td></tr>
<tr><td>Depression</td><td>Persistent low mood and loss of interest for two weeks or more, with changes in sleep, appetite, energy and concentration, feelings of worthlessness</td><td>Common with chronic illness; reduces adherence and recovery; screen and refer; treated with psychotherapy and antidepressants</td></tr>
<tr><td>Somatisation (somatic symptom disorder)</td><td>Distressing physical symptoms with excessive thoughts and behaviours about them, often without a matching medical cause</td><td>Repeated visits and tests; acknowledge the symptoms as real, avoid unnecessary medicines, coordinate care</td></tr></table>
<p>If a patient talks about hopelessness or self-harm, take it seriously, stay with them, and refer urgently to mental health services or a helpline.</p>

<h3>Coping strategies, resilience and stress management</h3>
<ul><li><b>Stress</b> is the response to demands that seem to exceed one's resources. Selye's general adaptation syndrome: alarm → resistance → exhaustion.</li>
<li><b>Coping</b> (Lazarus and Folkman): <b>problem-focused</b> coping changes the situation (planning, seeking information); <b>emotion-focused</b> coping manages feelings (relaxation, acceptance, support). Avoidance and substance use are unhelpful coping styles.</li>
<li><b>Resilience</b> is the ability to adapt and recover from adversity; strengthened by social support, optimism, problem-solving skills and meaning.</li>
<li><b>Stress management techniques:</b> deep breathing, progressive muscle relaxation, mindfulness and meditation, yoga, regular exercise, adequate sleep, time management, talking to others, and professional counselling when needed.</li></ul>
'''

U3 = '''
<h3>Elements and models of communication</h3>
<p><b>Elements:</b> sender, message, encoding, channel (medium), receiver, decoding, feedback, noise (barriers) and context.</p>
{{plate:communication-model}}
<table><tr><th>Model</th><th>Key idea</th></tr>
<tr><td>Linear (Shannon–Weaver)</td><td>One-way: sender → channel → receiver, with noise; no feedback</td></tr>
<tr><td>Interactive (Schramm)</td><td>Two-way with feedback; shared field of experience matters</td></tr>
<tr><td>Transactional</td><td>Both people send and receive at the same time, verbally and non-verbally, within a social and cultural context</td></tr>
<tr><td>Healthcare models (e.g. Calgary–Cambridge, SPIKES)</td><td>Structured consultation (initiating, gathering information, explaining, closing) and breaking bad news</td></tr></table>

<h3>Types of communication</h3>
<ul><li><b>Interpersonal:</b> one-to-one; verbal (words, tone) and non-verbal (eye contact, facial expression, posture, gestures, touch, personal space). Non-verbal cues often carry more emotional meaning than words.</li>
<li><b>Group:</b> team meetings, patient education sessions, support groups.</li>
<li><b>Mass:</b> health campaigns through TV, radio, newspapers, social media (immunisation drives, anti-tobacco messages).</li>
<li><b>Telehealth:</b> phone, video consultation, e-pharmacy and messaging; needs clear speech, checking understanding, and attention to privacy and consent.</li>
<li>Also <b>written</b> communication: prescriptions, labels, leaflets, records.</li></ul>

<h3>Barriers to effective communication in clinical settings</h3>
<table><tr><th>Type</th><th>Examples</th></tr>
<tr><td>Physical / environmental</td><td>Noise, lack of privacy, poor lighting, interruptions, time pressure</td></tr>
<tr><td>Physiological</td><td>Hearing or vision loss, pain, fatigue, speech problems, cognitive impairment</td></tr>
<tr><td>Psychological / emotional</td><td>Anxiety, fear, anger, denial, prejudice</td></tr>
<tr><td>Language and semantic</td><td>Different languages, medical jargon, abbreviations, low health literacy</td></tr>
<tr><td>Cultural and social</td><td>Different beliefs about illness and medicine, gender norms, taboos, status differences</td></tr>
<tr><td>Organisational</td><td>Hierarchy, poor handovers, lack of protocols</td></tr></table>

<h3>Active listening, questioning and empathy</h3>
<ul><li><b>Active listening:</b> give full attention, maintain appropriate eye contact, nod and use encouraging sounds, avoid interrupting, then <b>paraphrase</b> and <b>summarise</b> to confirm understanding. Remember SOLER: Sit squarely, Open posture, Lean slightly forward, Eye contact, Relaxed.</li>
<li><b>Questioning:</b> <b>open questions</b> ("How have you been taking your tablets?") explore and encourage detail; <b>closed questions</b> ("Do you take it with food?") get specific facts; avoid leading questions ("You don't drink, do you?") and multiple questions at once. Start open, then narrow down (funnel technique).</li>
<li><b>Empathy:</b> understanding and acknowledging the patient's feelings from their point of view ("That sounds worrying for you"). Different from sympathy, which is feeling pity.</li></ul>

<h3>Culturally appropriate and inclusive communication</h3>
<p>Respect the patient's language, beliefs, religion, diet and family roles; use trained interpreters rather than relatives where possible; avoid assumptions and stereotypes; use plain language, pictures and demonstrations for low literacy; adapt for disability (large print, sign language, easy-read); use gender-sensitive and respectful terms; ask about traditional or herbal remedies without judgement.</p>
'''

U4 = '''
<h3>Communicating with patients, caregivers and teams</h3>
<ul><li><b>With patients:</b> introduce yourself, confirm identity, use plain language, check understanding (teach-back), encourage questions, give written information, respect autonomy and involve them in decisions.</li>
<li><b>With caregivers:</b> involve them with the patient's permission, especially for children, the elderly and people with cognitive impairment; recognise caregiver stress.</li>
<li><b>With interdisciplinary teams:</b> clear, respectful, concise communication; structured handovers using <b>SBAR</b> (Situation, Background, Assessment, Recommendation); closed-loop communication (repeat back orders); speak up about safety concerns.</li></ul>

<h3>Delivering difficult news and handling emotional situations</h3>
<p>The <b>SPIKES</b> protocol for breaking bad news:</p>
<ol><li><b>S</b>etting: private, quiet place; sit down; allow time; involve family if the patient wishes.</li>
<li><b>P</b>erception: find out what the patient already knows ("What have you been told so far?").</li>
<li><b>I</b>nvitation: ask how much detail they want.</li>
<li><b>K</b>nowledge: give information in small chunks, in plain language, with a warning shot ("I'm afraid the results are not what we hoped").</li>
<li><b>E</b>motions: respond with empathy; allow silence and tears; acknowledge feelings.</li>
<li><b>S</b>trategy and summary: discuss next steps and support, and check understanding.</li></ol>
<p><b>Handling anger or distress:</b> stay calm, listen without interrupting, acknowledge the feeling ("I can see you're frustrated"), apologise for any inconvenience, avoid arguing, focus on solutions, set limits if behaviour becomes unsafe, and involve a senior colleague if needed.</p>

<h3>Legal and ethical issues in health communication</h3>
<ul><li><b>Confidentiality:</b> patient information is shared only with those directly involved in care or with the patient's consent; exceptions are legal requirements, notifiable diseases and serious risk to others. Protect records, screens and conversations.</li>
<li><b>Informed consent:</b> the patient must have capacity, receive adequate information (nature, benefits, risks, alternatives), understand it, and agree voluntarily; consent can be withdrawn. Parents or guardians consent for minors.</li>
<li>Other principles: autonomy, beneficence, non-maleficence, justice, truth-telling, privacy. Indian laws relevant to health data and records include the Digital Personal Data Protection Act 2023; professional conduct is guided by the Pharmacy Practice Regulations.</li></ul>

<h3>Writing patient records, reports and discharge summaries</h3>
<p><b>Good documentation</b> is accurate, complete, clear, objective, timely, legible, dated, timed and signed; uses only approved abbreviations; and never alters entries without a trace (corrections are struck through and initialled).</p>
<p><b>SOAP format</b> for clinical notes:</p>
<table><tr><th>Part</th><th>Contains</th><th>Example</th></tr>
<tr><td>S – Subjective</td><td>What the patient says: complaints, history</td><td>"Dizzy when standing for 3 days"</td></tr>
<tr><td>O – Objective</td><td>Measurable findings: vitals, lab results, examination</td><td>BP 98/60 standing, 122/80 sitting; K⁺ 3.4 mmol/L</td></tr>
<tr><td>A – Assessment</td><td>Interpretation, problems identified</td><td>Postural hypotension, likely due to new antihypertensive</td></tr>
<tr><td>P – Plan</td><td>Actions: treatment, monitoring, counselling, follow-up</td><td>Review dose with prescriber; advise rising slowly; recheck BP in 1 week</td></tr></table>
<p><b>Discharge summary:</b> patient details, dates of admission and discharge, diagnosis, key investigations and treatment, condition at discharge, discharge medicines (with changes highlighted), follow-up plan, warning signs and the name of the responsible clinician. A good summary prevents medication errors at the transition home.</p>

<h3>Technology and digital communication tools</h3>
<p>Electronic health records (EHR) and e-prescriptions, hospital information systems, telemedicine and teleconsultation (Telemedicine Practice Guidelines 2020 in India), e-Sanjeevani, the Ayushman Bharat Digital Mission (ABHA health IDs), SMS and app-based medication reminders, patient portals, and AI tools for documentation. Benefits: speed, legibility, access and continuity. Risks: data breaches, the digital divide, loss of personal contact and over-reliance on technology; always protect privacy and verify information.</p>
'''

U5 = '''
<h3>Health belief model and illness behaviour</h3>
{{plate:health-belief-model}}
<p><b>Illness behaviour</b> is how people notice symptoms, interpret them, and act (seek care, self-medicate, ignore). The <b>sick role</b> (Parsons) gives a sick person exemption from normal duties, with the obligation to want to get well and to seek help. Delays in seeking care can come from fear, cost, stigma, cultural beliefs or misinterpreting symptoms.</p>

<h3>Psychosomatic illness and the mind–body connection</h3>
<p>Psychological stress acts on the body through the <b>hypothalamic–pituitary–adrenal axis</b> (cortisol) and the <b>sympathetic nervous system</b> (adrenaline), affecting heart rate, BP, immunity, gut function and inflammation. Conditions in which stress plays a strong role include hypertension, peptic ulcer and irritable bowel syndrome, tension headache and migraine, asthma flare-ups, psoriasis and eczema flares, and the course of diabetes and heart disease. Psychosomatic does not mean imaginary: the symptoms are real, and treatment addresses both mind and body.</p>

<h3>Behaviour change theories in treatment adherence</h3>
<p><b>Adherence</b> is the extent to which a patient's behaviour (taking medicines, diet, lifestyle) matches the agreed recommendations. Non-adherence can be <b>unintentional</b> (forgetting, confusion, cost) or <b>intentional</b> (side effects, beliefs, feeling well).</p>
{{plate:ttm}}
<p><b>Cognitive behavioural therapy (CBT)</b> is based on the idea that thoughts, feelings and behaviours are linked. It helps people identify unhelpful thoughts ("medicines are just chemicals that will damage my kidneys"), test them against evidence, and build new behaviours (pill organisers, linking doses to daily routines, problem-solving side effects). It is effective for depression and anxiety and is used to support adherence and lifestyle change.</p>
<p>Practical adherence strategies: simplify the regimen (once daily, combination tablets), clear counselling and written instructions, pill boxes and phone reminders, involving family, regular follow-up, and addressing cost and side effects.</p>

<h3>Psychological first aid and crisis communication</h3>
<p><b>Psychological first aid (PFA)</b> is humane, supportive help for people in distress after a crisis (accident, disaster, sudden bad news). WHO's three action principles: <b>Look</b> (check safety and urgent needs), <b>Listen</b> (approach, ask about needs and concerns, listen without pressuring them to talk) and <b>Link</b> (connect to practical help, information, loved ones and services). It is not professional counselling and does not force people to recount events.</p>
<p><b>Crisis communication</b> (public health emergencies, drug recalls, outbreaks): be first, be right, be credible; give clear, consistent, simple messages; express empathy; say what is known and unknown; tell people what they can do; update regularly; and counter rumours and misinformation.</p>

<h3>Mental health promotion and stigma reduction</h3>
<p><b>Mental health promotion</b> builds well-being in everyone: life skills, stress management, exercise, sleep, social connection, early help-seeking and supportive workplaces and schools.</p>
<p><b>Stigma</b> is negative stereotyping that leads to discrimination and stops people seeking help. Reduce it through communication by using person-first, respectful language ("a person with schizophrenia", not "a schizophrenic"), avoiding words like "crazy" or "addict", challenging myths with facts, sharing recovery stories, education and contact with people who have lived experience, and treating mental illness like any other illness. In India, the Mental Healthcare Act 2017 protects the rights of people with mental illness, and Tele-MANAS (14416) offers free mental health support by phone.</p>
'''

notes_page('bp103t', 'BP103T', 'Healthcare Psychology and Communication Skills',
 'Exam-ready notes for all five units, with animations of the communication process, the stages of change and the health belief model.',
 [('Introduction to psychology in healthcare', '3 hours', U1),
  ('Developmental and behavioural psychology', '3 hours', U2),
  ('Foundations of health communication', '3 hours', U3),
  ('Professional communication in healthcare settings', '3 hours', U4),
  ('Health psychology and behavioural interventions', '3 hours', U5)],
 [comm, ttm, hbm], css, accent=P, quiz=Q103, exam=E103)
