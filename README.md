# FORCE AI

PROOF of Concept Pre Alpha

FORCE AI is combination of Googles new Career AI Tool and the ASVAB.

```
1. Define the Core Inputs
ASVAB-like Aptitude Dimensions
Arithmetic reasoning, word knowledge, paragraph comprehension, mechanical comprehension, electronics, coding/symbol recognition, etc.
These give a baseline on what someone can do.
AI Career Tool Inputs
Personality preferences, values, lifestyle priorities, geographic/job market data, pay expectations, trending skills.
These show what someone wants to do and where the economy is heading.

2. Build a Hybrid Model
Step 1: Skill Baseline
Use an ASVAB-style assessment (shortened/adapted if needed) to generate an aptitude profile.
This could be digitized and fed into a scoring engine.

Step 2: AI Preference Mapping
Collect user preferences via adaptive Q&A or even embeddings-based matching to career databases.
Incorporate Google’s career data sources (O*NET, LinkedIn, labor statistics, etc.) for up-to-date job clusters.

Step 3: Matchmaking Layer
Combine both:
High aptitude in electronics + interest in hands-on technical work = avionics or robotics tech.
High verbal aptitude + strong values in service = legal, teaching, counseling.
Moderate aptitude across many + interest in teamwork = project management, logistics.

3. AI-Enhanced Outputs
Career “Fit Score”: weighted between aptitude (objective skills) and preferences (subjective desires).
Training/Education Recommendations: based on gaps—AI suggests bootcamps, degrees, or certifications.
Pathway Simulation: AI could show short-term vs long-term projections (entry roles → growth roles → high-impact positions).
Adaptive Career Coach: continue refining suggestions as the user gains new skills or shifts interests.

4. Implementation Approaches
Prototype:
Build a web app with React + Node.js (like the OSINT tool you’re already making).
Use Python for the assessment logic (test scoring, adaptive questioning).
Integrate Google’s career API (if open) or scrape O*NET datasets for career data.
AI Layer:
A transformer model or embedding-based similarity search (e.g., OpenAI embeddings or local models) to map skills/preferences to jobs.
Could also run a “career persona” generator that tells the user: “Based on your scores, you’re like 70% Engineer, 20% Analyst, 10% Creative Strategist.”
```

## Sections

```
# ASVAB→AI Career Scoring Matrix (v1)

A practical bridge between ASVAB‑style aptitudes and modern, AI‑assisted career matching.

---

## 0) How to use this matrix

1. **Administer subtests** (or import existing ASVAB line scores). Convert raw to **percentiles (0–100)**.
2. Compute **Composite Indices** below.
3. For each **Career Family**, apply the weight vector to get an **Aptitude Fit** (0–100).
4. Blend with **Preference Fit** (from your AI career questionnaire) → **Final Fit**.

**Default blend**: `Final Fit = 0.60 × Aptitude Fit + 0.40 × Preference Fit`
(Adjustable per user: 0.5–0.8 aptitude weight depending on how “ability‑led” they want the match.)

**Bands**:

* High: ≥ 75
* Solid: 60–74
* Emerging: 45–59
* Explore: < 45

---

## 1) Subtests → Core Competencies

| Code | Subtest (ASVAB or modern equivalent) | What it measures                                           | Example items                                 |
| ---- | ------------------------------------ | ---------------------------------------------------------- | --------------------------------------------- |
| GS   | General Science                      | Conceptual science knowledge across bio/chem/physics/earth | Interpreting a simple circuit/biology diagram |
| AR   | Arithmetic Reasoning                 | Quant applied to word problems                             | Multi‑step percent/ratio problems             |
| MK   | Mathematics Knowledge                | Formal math knowledge (algebra/geometry)                   | Algebraic manipulation, functions             |
| WK   | Word Knowledge                       | Vocabulary & synonym/analogy mapping                       | Best synonym, contextual meaning              |
| PC   | Paragraph Comprehension              | Reading for inference/structure                            | Identify claim, evidence, tone                |
| EI   | Electronics Information              | Circuits, components, signals                              | Ohm’s law, series/parallel, logic             |
| MC   | Mechanical Comprehension             | Forces, levers, fluids, kinematics                         | Pulley/gear problems, torque                  |
| AS   | Auto & Shop                          | Tools, materials, fabrication basics                       | Tool selection, materials                     |
| AO   | Assembling Objects                   | Spatial visualization                                      | 2D/3D assembly ordering                       |
| CS*  | Coding & Symbolic Speed (modern)     | Pattern‑to‑symbol mapping, code snippets, logic            | Trace small code; regex/pattern match         |

> *CS is a modern supplement replacing legacy Coding Speed with short code‑tracing & symbol mapping. If unavailable, approximate via AR+AO.

---

## 2) Composite Indices (normalized 0–100)

Compute each as a **weighted mean of percentiles**.

* **STEM‑Core (SC)** = 0.30·MK + 0.25·AR + 0.20·EI + 0.15·MC + 0.10·AO
* **Data/Compute (DC)** = 0.35·MK + 0.25·AR + 0.25·CS + 0.10·PC + 0.05·WK
* **Systems/Mech (SM)** = 0.30·MC + 0.25·AS + 0.20·EI + 0.15·AO + 0.10·AR
* **Health/Science (HS)** = 0.30·GS + 0.25·PC + 0.20·MK + 0.15·AR + 0.10·WK
* **Language/Comms (LC)** = 0.40·PC + 0.35·WK + 0.15·AR + 0.10·GS
* **Operations/Logistics (OL)** = 0.35·AR + 0.25·PC + 0.20·MC + 0.10·AS + 0.10·AO

---

## 3) Career Families → Weight Vectors

**Aptitude Fit** for a family = weighted mean of **subtests** and/or **composites** below. (Use what you have.)

### A) Software, Data, & AI

| Track           | Weights (preferred inputs → fallback)                                                              | Threshold hints       | Sample roles                 | Starter training                        |
| --------------- | -------------------------------------------------------------------------------------------------- | --------------------- | ---------------------------- | --------------------------------------- |
| SWE (General)   | 0.30·DC + 0.25·SC + 0.15·PC + 0.15·WK + 0.15·AO  (fallback: 0.35·MK + 0.25·AR + 0.20·CS + 0.20·PC) | ≥70 good; ≥80 stretch | Software Eng, Full‑stack Dev | CS50/OSS projects; algorithms & systems |
| Data Eng        | 0.40·DC + 0.25·SC + 0.20·OL + 0.15·PC                                                              | ≥68                   | Data Engineer, ETL/Platform  | SQL, Python, cloud data, IaC            |
| Data Science/ML | 0.45·DC + 0.25·SC + 0.15·HS + 0.15·LC                                                              | ≥72                   | DS/ML, MLE                   | Stats, ML, notebooks→prod               |
| Cybersecurity   | 0.35·DC + 0.25·SC + 0.20·OL + 0.20·EI                                                              | ≥65                   | SecOps, AppSec, Blue/Red     | Networks, Linux, threat modeling        |

### B) Hardware, Robotics, & Embedded

| Track              | Weights                                         | Threshold | Sample roles              | Starter training                 |
| ------------------ | ----------------------------------------------- | --------- | ------------------------- | -------------------------------- |
| Embedded FW        | 0.30·SC + 0.25·EI + 0.20·SM + 0.15·DC + 0.10·AO | ≥68       | Embedded Eng, IoT FW      | C/C++, RTOS, oscilloscope basics |
| Robotics Tech      | 0.30·SM + 0.25·SC + 0.20·DC + 0.15·OL + 0.10·AO | ≥65       | Robotics Tech/Integration | ROS, kinematics, controls        |
| Avionics/Aero Tech | 0.30·EI + 0.25·MC + 0.20·AO + 0.15·SC + 0.10·OL | ≥66       | Avionics Tech, UAS maint. | FAA A&P path, avionics certs     |

### C) Trades & Advanced Manufacturing

| Track             | Weights                                         | Threshold | Roles                       | Starter training         |
| ----------------- | ----------------------------------------------- | --------- | --------------------------- | ------------------------ |
| Mech/Industrial   | 0.35·SM + 0.25·OL + 0.20·SC + 0.10·LC + 0.10·GS | ≥60       | Millwright, Industrial Tech | OSHA, PLC basics, CAD    |
| Electrical Trades | 0.40·EI + 0.25·SM + 0.20·OL + 0.15·SC           | ≥62       | Electrician, Controls Tech  | NEC, apprenticeship, PLC |
| Precision/CNC     | 0.35·AO + 0.25·SM + 0.20·SC + 0.20·OL           | ≥60       | CNC Machinist, Tool & Die   | GD&T, CNC, metrology     |

### D) Health, Bio, & Lab

| Track         | Weights                                         | Threshold | Roles                         | Starter training           |
| ------------- | ----------------------------------------------- | --------- | ----------------------------- | -------------------------- |
| Clinical Tech | 0.35·HS + 0.25·PC + 0.20·OL + 0.10·SC + 0.10·LC | ≥60       | Rad Tech, Lab Tech, EMT       | A&P, cert paths (EMT, CPT) |
| Biotech/Lab   | 0.40·HS + 0.25·SC + 0.20·DC + 0.15·LC           | ≥65       | Lab Associate, QA, Bioprocess | Pipetting, GLP, stats      |

### E) Business, Ops, & Public Sector

| Track            | Weights                               | Threshold | Roles                  | Starter training              |
| ---------------- | ------------------------------------- | --------- | ---------------------- | ----------------------------- |
| Project/Program  | 0.35·OL + 0.25·LC + 0.20·SC + 0.20·PC | ≥60       | PM/Program/Coordinator | PM fundamentals, spreadsheets |
| Supply/Logistics | 0.40·OL + 0.25·SM + 0.20·PC + 0.15·LC | ≥60       | Ops Analyst, Planner   | Excel+SQL, ops sims           |
| Intel/Analyst    | 0.35·LC + 0.30·DC + 0.20·OL + 0.15·HS | ≥64       | Research/Intel/Policy  | OSINT, analytic tradecraft    |

### F) Creative, Legal, & Education

| Track              | Weights                               | Threshold | Roles                    | Starter training            |
| ------------------ | ------------------------------------- | --------- | ------------------------ | --------------------------- |
| Tech Writing/Comms | 0.45·LC + 0.20·PC + 0.20·DC + 0.15·SC | ≥62       | Tech Writer, Content Eng | Style guides, docs tooling  |
| Legal/Paralegal    | 0.45·LC + 0.30·PC + 0.15·OL + 0.10·SC | ≥65       | Paralegal, Compliance    | Legal research, case mgmt   |
| Education/Training | 0.50·LC + 0.25·PC + 0.15·HS + 0.10·OL | ≥60       | Instructor, Trainer      | Instructional design basics |

---

## 4) Preference Fit (AI Questionnaire)

Collect the following (0–100 scales):

* **Work context**: hands‑on vs. analytical; indoor vs. field; individual vs. team; travel vs. home‑based.
* **Values**: impact, pay, stability, creativity, service, prestige, autonomy.
* **Constraints**: location, schedule, clearance eligibility, physical limits.
* **Interests**: RIASEC‑like (Realistic, Investigative, Artistic, Social, Enterprising, Conventional).

Compute **Preference Fit** per family via cosine similarity between the user vector and the family centroid (predefined per track).

---

## 5) Final Fit & Ranking

1. Compute **Aptitude Fit** for each family.
2. Compute **Preference Fit** via similarity.
3. **Final Fit** = `AptitudeWeight * Aptitude + (1−AptitudeWeight) * Preference`.
4. Sort, display top 5 tracks with **next‑step training** suggestions.

**Recommended defaults**: AptitudeWeight = 0.60 for career‑switchers; 0.70 for early‑career.

---

## 6) Example Profiles

**Example 1 — “Engineer‑Builder”**
Percentiles: MK 78, AR 82, EI 76, MC 74, AO 65, GS 60, PC 55, WK 52, AS 70, CS 68.
Highlights: SC≈76, SM≈73, DC≈69.
Top Fits: Embedded FW (74), Electrical Trades (73), Robotics Tech (72).

**Example 2 — “Analyst‑Communicator”**
Percentiles: PC 84, WK 88, AR 66, MK 62, GS 58, DC 60, OL 68.
Top Fits: Tech Writing (78), Intel/Analyst (72), Project/Program (70).

---
```

## Sample Questions

```
📋 Sample Question Bank (v1)
1. Arithmetic Reasoning (AR)

Measures: quantitative problem solving in real-world contexts
A drone battery lasts 24 minutes. If a replacement battery lasts 30% longer, how many minutes will it last?
A) 28.6
B) 30
C) 31.2
D) 32

A developer team delivers 12 features in 6 weeks. At the same pace, how many features in 20 weeks?
A) 30
B) 36
C) 40
D) 44

2. Mathematics Knowledge (MK)

Measures: formal math, algebra, geometry
Solve for x: 2x + 5 = 19
A) 5
B) 6
C) 7
D) 8

If a circle has radius 7 cm, what is its area (π ≈ 3.14)?
A) 49
B) 98
C) 153.9
D) 196

3. Word Knowledge (WK)
Measures: vocabulary & synonym recognition
Which word is most similar to innovative?
A) Traditional
B) Creative
C) Obsolete
D) Passive

Choose the best synonym for analyze:
A) Break down
B) Ignore
C) Expand
D) Complicate

4. Paragraph Comprehension (PC)
Measures: reading for inference
Passage:
“Data engineers design systems that move and transform large volumes of data. They ensure reliability, scalability, and security of the pipelines.”
Question:
According to the passage, the primary focus of a data engineer is:
A) Designing user interfaces
B) Moving and transforming data reliably
C) Building mobile applications
D) Writing novels about databases

5. Electronics Information (EI)
Measures: circuits, signals, components
In a simple series circuit, if the resistance is doubled while voltage stays constant, what happens to the current?
A) Doubled
B) Halved
C) Stays the same
D) Zero
Which component stores electrical energy for later use?
A) Resistor
B) Inductor
C) Capacitor
D) Diode

6. Mechanical Comprehension (MC)
Measures: forces, levers, gears
If a lever arm is doubled in length, the force required to lift the same weight is:
A) Doubled
B) Halved
C) Same
D) Zero
Which gear arrangement reverses the direction of rotation?
A) Two gears
B) Three gears in a row
C) Four gears in a row
D) Gear and belt

7. Assembling Objects (AO)
Measures: spatial visualization
(Typically diagram-based—here’s a text approximation)
Which net can fold into a cube?
A) Six squares in a row
B) Four squares in a line with two attached on opposite sides
C) A “T” shape of five squares
D) Three squares in an L-shape

8. Coding & Symbolic Speed (CS)
Measures: code tracing & pattern recognition
What will this code print?
python\nx = 3\ny = 2\nprint(x * y + x)\n\n- A) 6
B) 8
C) 9
D) 12

Regex a.b will match which string?
A) ab
B) axb
C) a\\nb
D) a

9. Preference Questionnaire (AI Layer)
(Not scored like ASVAB—these map to the Preference Fit centroids.)
Do you prefer work that is hands-on (using tools, equipment) or analytical (problem solving with data)?
Scale 0–100
How important is stability (long-term security, predictable work environment)?
Scale 0–100
How much do you value creativity in your career?
Scale 0–100
```