# Smart Resume Analyzer with AI-Based Feedback ✨

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/framework-Flask%203.x-green.svg)](https://flask.palletsprojects.com/)
[![NLP](https://img.shields.io/badge/AI%2FNLP-Scikit--learn%20%7C%20Regex-orange.svg)](https://scikit-learn.org/)
[![Database](https://img.shields.io/badge/database-SQLite-lightgrey.svg)](https://www.sqlite.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Capstone](https://img.shields.io/badge/Capstone-SkillOrbit-purple.svg)](https://www.skill-orbit.co.in)

> **Artificial Intelligence Capstone Project**  
> Developed for the **SkillOrbit Internship Program** (Intermediate Level: 6/10)  
> Track: HR-Tech, Recruitment Automation & ATS Systems  
> Submission Deadline: **October 2026**

---

## 📌 Project Overview

The **Smart Resume Analyzer** is an AI-powered web application that evaluates candidate resumes against industry hiring standards and Applicant Tracking System (ATS) requirements. The platform analyzes resumes in **PDF** and **DOCX** formats, evaluates structural completeness, extracts key technical competencies, calculates a transparent **100-point resume score**, identifies missing job-specific keywords, and delivers prioritized, actionable suggestions for improvement.

---

## 🚀 Key Modules & Features

### 📄 Module 1: Resume Upload & Parsing
- Multi-format document parser supporting **PDF** (`pypdf`) and **Word** (`python-docx`).
- Automated contact entity extraction: Candidate Name, Email, Phone Number, LinkedIn, and GitHub links.
- Semantic section segmentation: Summary, Education, Experience, Skills, Projects, and Certifications.
- Document metrics: Word count, bullet point density, and character count.

### 📊 Module 2: 100-Point Resume Score Analyzer
Transparent, multi-dimensional scoring rubric evaluating:
1. **Structure & Completeness (25 pts):** Presence of all 5 standard resume sections.
2. **Contact & Professional Links (15 pts):** Name, verified email, valid phone, and portfolio links.
3. **Action Verbs & Impact Quantification (25 pts):** Strong power verbs and measurable KPI metrics (%, $, numbers).
4. **Technical Skills Breadth (20 pts):** Density of verified technical competencies.
5. **Formatting & Length Balance (15 pts):** Optimal word count (350–850 words) and bullet points.

### 🎯 Module 3: ATS Keyword Checker
- Benchmarking against industry-curated skill taxonomies for high-demand roles:
  - **Data Analyst**
  - **Web / Full Stack Developer**
  - **AI / Machine Learning Engineer**
  - **Cloud / DevOps Engineer**
  - **Software Engineer**
  - **Cybersecurity Analyst**
- **Custom Job Description Support:** Allows users to paste any custom job posting to compute **TF-IDF cosine similarity**.
- Visual categorization into **Matched Skills** (Green) vs. **Missing Skills** (Red).

### 💡 Module 4: Smart AI Feedback System
Rule-based recommendation engine categorizing improvements into three priority tiers:
- 🔴 **High Priority:** Immediate disqualifiers (missing contact information, zero quantifiable metrics, missing projects).
- 🟡 **Medium Priority:** Competitive enhancements (missing modern frameworks, weak action verbs, length imbalances).
- 🟢 **Low Priority:** Professional refinements (recommended certifications, bullet point formatting, targeted summaries).

### 📈 Module 5: Interactive Dashboard & Report Generation
- **Visual Score Gauge:** Overall resume score (0–100) with grade badge (A+, A, B, C).
- **Competency Radar Chart:** 5-axis visual comparison of candidate performance vs. ideal industry baseline using **Chart.js**.
- **Interactive Skill Cloud:** Dynamic filtering for matched and missing skills.
- **Evaluation History:** Relational persistence in **SQLite** with search and filter capabilities.
- **Printable Formal Report:** Clean print-to-PDF stylesheet for submission and sharing.

---

## 🏗️ System Architecture

```
User Upload (PDF / DOCX)
          │
          ▼
┌───────────────────────────────────────┐
│ Module 1: Text & Entity Extraction    │
│ (pypdf, python-docx, Regex Parser)    │
└──────────────────┬────────────────────┘
                   │ Extracted Text & Entities
                   ▼
┌───────────────────────────────────────┬───────────────────────────────────────┐
│ Module 3: ATS Keyword Matching        │ Module 2: 100-Point Rubric Analyzer   │
│ • Role Taxonomy Matching              │ • Structure & Completeness (/25)      │
│ • TF-IDF Cosine Similarity            │ • Contact Information (/15)           │
│ • Matched vs Missing Skill Matrix     │ • Impact Verbs & Metrics (/25)        │
│                                       │ • Technical Depth (/20)               │
│                                       │ • Formatting & Length (/15)           │
└──────────────────┬────────────────────┴──────────────────┬────────────────────┘
                   │                                       │
                   └──────────────────┬────────────────────┘
                                      │
                                      ▼
                   ┌───────────────────────────────────────┐
                   │ Module 4: Smart Feedback Engine       │
                   │ (High / Medium / Low Priority Logic)  │
                   └──────────────────┬────────────────────┘
                                      │
                                      ▼
                   ┌───────────────────────────────────────┐
                   │ Module 5: Interactive Dashboard & DB  │
                   │ • SQLite Storage (`evaluations`)      │
                   │ • Chart.js Radar Chart Visualizer     │
                   │ • Printable Formal PDF Report         │
                   └───────────────────────────────────────┘
```

---

## 📂 Repository Structure

```
smart-resume-analyzer/
├── app.py                      # Flask Application entry point & RESTful routes
├── config.py                   # App configuration (file limits, DB path, secret key)
├── database.py                 # SQLite database models & query handlers
├── requirements.txt            # Python dependencies
├── Procfile                    # Render / Heroku deployment process configuration
├── render.yaml                 # Render cloud deployment blueprint
├── vercel.json                 # Vercel deployment configuration
├── analyzer/                   # Core AI / NLP Processing Engine
│   ├── __init__.py
│   ├── parser.py               # Module 1: Resume Upload & Parsing
│   ├── scorer.py               # Module 2: 100-Point Resume Scoring
│   ├── ats_checker.py          # Module 3: ATS Keyword Matching
│   ├── feedback_engine.py      # Module 4: Smart Feedback Generation
│   └── role_taxonomy.py        # Curated industry benchmark skills taxonomy
├── static/                     # Frontend Assets
│   ├── css/style.css           # Custom CSS styling (SaaS theme, responsive, badges)
│   └── js/
│       ├── main.js             # Drag-and-drop file upload & dynamic UI
│       └── charts.js           # Chart.js Radar chart & score visualizers
├── templates/                  # Frontend HTML Templates (Bootstrap 5)
│   ├── base.html               # Base layout with navbar and footer
│   ├── index.html              # Home upload page with target role selector
│   ├── dashboard.html          # Module 5: Interactive evaluation dashboard
│   ├── history.html            # Evaluation history table with search filter
│   └── report_view.html        # Clean, printable/downloadable candidate report
├── sample_resumes/             # Pre-built realistic test resumes
│   ├── John_Doe_Data_Analyst.pdf
│   ├── Sarah_Chen_AI_Engineer.docx
│   └── Junior_Developer_Needs_Improvement.pdf
├── docs/                       # Internship Deliverable Documentation
│   ├── Project_Report.md       # Comprehensive Formal Capstone Project Report
│   ├── Presentation_Deck.md    # 10-Slide Presentation Deck Transcript & Notes
│   └── Demo_Video_Script.md    # Step-by-Step 3-5 Minute Video Recording Script
├── scripts/                    # Automation Scripts
│   ├── generate_sample_resumes.py  # Generates test sample resumes
│   └── generate_presentation.py    # Generates PowerPoint (.pptx) file
└── Smart_Resume_Analyzer_Presentation.pptx # Generated 10-Slide PPT Presentation
```

---

## 🛠️ Installation & Local Setup

### 1. Prerequisites
- Python 3.10 or higher
- Git

### 2. Clone the Repository
```bash
git clone <your-github-repo-url>
cd smart-resume-analyzer
```

### 3. Create and Activate Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🧪 Testing with Sample Resumes

We provide three pre-built test resumes in the `sample_resumes/` folder:
1. `sample_resumes/John_Doe_Data_Analyst.pdf` — Strong candidate profile (Score: ~92/100, ATS Match: ~88%).
2. `sample_resumes/Sarah_Chen_AI_Engineer.docx` — Word document test case (Score: ~89/100, ATS Match: ~84%).
3. `sample_resumes/Junior_Developer_Needs_Improvement.pdf` — Developing profile triggering High Priority recommendations (Score: ~42/100).

---

## ☁️ Deployment Instructions

### Deploy to Render (Recommended)
1. Push your repository to GitHub.
2. Sign in to [Render](https://render.com) and create a **New Web Service**.
3. Connect your repository.
4. Render automatically detects `render.yaml` or use:
   - **Environment:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Click **Deploy Web Service**.

### Deploy to Vercel
1. Install Vercel CLI: `npm i -g vercel`.
2. Run `vercel` in the project root.
3. The project will deploy using the included `vercel.json` configuration.

---

## 📦 Capstone Project Deliverables Checklist

- [x] **Complete Source Code:** Full modular Python Flask application.
- [x] **Project Documentation:** Comprehensive `README.md` with system design.
- [x] **PPT Presentation Deck:** `Smart_Resume_Analyzer_Presentation.pptx` (10 widescreen slides).
- [x] **Project Report:** Academic-grade Capstone Report in `docs/Project_Report.md`.
- [x] **Deployment Configurations:** `Procfile`, `render.yaml`, `vercel.json`.
- [x] **Demo Video Script:** Step-by-step walkthrough in `docs/Demo_Video_Script.md`.
- [x] **Sample Resumes:** Pre-generated PDF and DOCX files in `sample_resumes/`.

---

## 👥 Author & Acknowledgements

- **Developer:** Srushti
- **Internship Platform:** [SkillOrbit](https://www.skill-orbit.co.in)
- **Capstone Track:** Artificial Intelligence & HR-Tech Systems (October 2026)
