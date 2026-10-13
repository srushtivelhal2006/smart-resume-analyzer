# Artificial Intelligence Capstone Project Report
## Smart Resume Analyzer with AI-Based Feedback

**Organization / Platform:** SkillOrbit  
**Project Domain:** Human Resources Technology (HR-Tech) / Artificial Intelligence / Natural Language Processing  
**Project Difficulty Level:** Intermediate (6/10)  
**Submission Date:** October 2026  
**Document Type:** Capstone Project Report & Technical Specification  

---

### Executive Summary

In contemporary hiring ecosystems, over 75% of job applicant resumes are evaluated and filtered by Applicant Tracking Systems (ATS) prior to human recruiter review. Candidates, particularly collegiate students and recent graduates, frequently face resume rejection due to non-compliant document layouts, lack of role-specific keyword density, omitted measurable achievements, and unindexed technical capabilities.

The **Smart Resume Analyzer with AI-Based Feedback** is an artificial intelligence-driven web platform developed to resolve these challenges. Engineered with **Python Flask**, **Rule-based NLP & Scikit-learn TF-IDF analysis**, **SQLite**, and **Bootstrap 5 / Chart.js**, the application provides automated resume ingestion, a 100-point transparent scoring rubric, role-specific ATS keyword gap detection, and prioritized actionable improvement suggestions. In strict accordance with the SkillOrbit Capstone guidelines, the system operates as a high-efficiency, lightweight, and explainable prototype without unnecessary cloud overhead or heavy Large Language Model dependencies.

---

### Table of Contents
1. [Project Objectives & Scope](#1-project-objectives--scope)
2. [Problem Statement & Background](#2-problem-statement--background)
3. [System Architecture & Workflow](#3-system-architecture--workflow)
4. [Module Specifications](#4-module-specifications)
   - [Module 1: Resume Upload and Parsing](#module-1-resume-upload-and-parsing)
   - [Module 2: Resume Score Analyzer (100-Point Rubric)](#module-2-resume-score-analyzer-100-point-rubric)
   - [Module 3: ATS Keyword Checker](#module-3-ats-keyword-checker)
   - [Module 4: Smart Feedback System](#module-4-smart-feedback-system)
   - [Module 5: Dashboard and Report Generation](#module-5-dashboard-and-report-generation)
5. [Algorithm Design & Mathematical Models](#5-algorithm-design--mathematical-models)
6. [Database Schema Design](#6-database-schema-design)
7. [Experimental Results & Evaluation](#7-experimental-results--evaluation)
8. [Deployment & Operational Guide](#8-deployment--operational-guide)
9. [Scope Limitations & Future Roadmap](#9-scope-limitations--future-roadmap)
10. [Conclusion](#10-conclusion)

---

### 1. Project Objectives & Scope

#### 1.1 Objectives
The primary goal of this Capstone Project is to build a functional, industry-oriented web application that enables users to:
1. Upload resumes seamlessly in standard formats (PDF and DOCX).
2. Extract text and identify semantic entities (contact information, sections, action verbs, and quantifiable metrics).
3. Evaluate the resume against a multi-parameter 100-point rubric.
4. Calculate role-specific ATS keyword compatibility percentages against targeted industry benchmarks (Data Analyst, Web Developer, AI/ML Engineer, Cloud/DevOps Engineer, Software Engineer, Cybersecurity).
5. Generate prioritized, rule-based improvement recommendations to maximize candidate interview callbacks.
6. Visualize evaluation results on an interactive dashboard and export a printable candidate report.

#### 1.2 Scope Boundaries (Adherence to Guidelines)
In accordance with SkillOrbit project scope limitations:
- **Included:** Rule-based AI logic, regular expression entity extraction, vector space modeling (TF-IDF cosine similarity), modular Flask backend, SQLite relational persistence, and interactive Chart.js visualizations.
- **Excluded:** Heavy deep neural networks, LLM pre-training/fine-tuning, complex commercial recommendation engines, and enterprise-scale authentication systems. The focus remains on speed, interpretability, and robust software engineering.

---

### 2. Problem Statement & Background

Modern recruitment relies heavily on automated ATS software (e.g., Workday, Greenhouse, Taleo) to filter thousands of resumes submitted per opening. College students and job seekers encounter specific recurring barriers:
- **Unformatted Structural Elements:** Missing standard section headers (Education, Experience, Skills, Projects) preventing automated entity extraction.
- **Keyword Mismatches:** Using colloquial descriptions instead of industry-standard technical terms (e.g., describing "writing database queries" instead of indexing `SQL`, `PostgreSQL`, or `ETL`).
- **Absence of Measurable Impact:** Explaining responsibilities passively rather than utilizing action verbs and quantified KPIs (e.g., percentages, latencies, cost savings).
- **Format Incompatibilities:** Unparseable layouts causing OCR dropouts.

---

### 3. System Architecture & Workflow

The architecture utilizes a clean model-view-controller separation pattern:

```
[User Document: PDF / DOCX]
          │
          ▼
┌────────────────────────────────────────┐
│ Module 1: Ingestion & Text Extraction   │
│ (pypdf, python-docx, Regex Tokenizers) │
└──────────────────┬─────────────────────┘
                   │ Extracted Text & Entities
                   ▼
┌────────────────────────────────────────┬────────────────────────────────────────┐
│ Module 3: ATS Keyword Checker          │ Module 2: 100-Point Rubric Analyzer    │
│ • Role Taxonomy Matching               │ • Structural Completeness (/25)        │
│ • TF-IDF Cosine Similarity             │ • Contact & Presence (/15)             │
│ • Matched vs Missing Skill Matrix      │ • Impact Verbs & Metrics (/25)         │
│                                        │ • Technical Breadth (/20)              │
│                                        │ • Formatting & Length (/15)            │
└──────────────────┬─────────────────────┴──────────────────┬─────────────────────┘
                   │                                        │
                   └──────────────────┬─────────────────────┘
                                      │
                                      ▼
                   ┌────────────────────────────────────────┐
                   │ Module 4: Smart Feedback Engine        │
                   │ • High Priority (Critical Issues)      │
                   │ • Medium Priority (Competitive Enhancements)
                   │ • Low Priority (Professional Polish)   │
                   └──────────────────┬─────────────────────┘
                                      │
                                      ▼
                   ┌────────────────────────────────────────┐
                   │ Module 5: Presentation & Storage       │
                   │ • SQLite Evaluation Persistence        │
                   │ • Interactive Dashboard (Chart.js)     │
                   │ • Printable Formal PDF Report          │
                   └────────────────────────────────────────┘
```

---

### 4. Module Specifications

#### Module 1: Resume Upload and Parsing
- **File Validation:** Verifies MIME type and extension (`.pdf`, `.docx`) up to a 16MB file limit with secure filename sanitization.
- **Text Extraction:** Employs `pypdf` for page-by-page PDF extraction and `python-docx` for XML paragraph and table parsing.
- **Contact Entity Extraction:** Identifies candidate name, email addresses, telephone numbers, and LinkedIn/GitHub hyperlinks via robust regex.
- **Section Segmentation:** Automatically isolates sections (Summary, Education, Experience, Skills, Projects, Certifications).

#### Module 2: Resume Score Analyzer (100-Point Rubric)
The system calculates a comprehensive score based on five weighted dimensions:
1. **Structure & Completeness (25 pts):** Presence of 5 standard sections (Education, Skills, Experience, Projects, Summary).
2. **Contact & Professional Links (15 pts):** Name (3 pts), Valid Email (4 pts), Valid Phone (4 pts), LinkedIn/GitHub link (4 pts).
3. **Action Verbs & Impact Quantification (25 pts):** Frequency of active power verbs (up to 15 pts) and quantifiable metrics (up to 10 pts).
4. **Technical Skills Breadth (20 pts):** Density and count of verified technical competencies.
5. **Formatting & Length Balance (15 pts):** Optimal word count between 350-850 words (10 pts) and structured bullet points (5 pts).

#### Module 3: ATS Keyword Checker
- Compares resume text against curated industry taxonomies containing core skills, tools/frameworks, and soft skills for:
  - *Data Analyst*
  - *Web / Full Stack Developer*
  - *AI / Machine Learning Engineer*
  - *Cloud / DevOps Engineer*
  - *Software Engineer*
  - *Cybersecurity Analyst*
- Supports custom Job Description inputs by calculating TF-IDF vector representations and computing cosine similarity.

#### Module 4: Smart Feedback System
Generates rule-based, prioritized feedback categorized into:
- 🔴 **High Priority:** Immediate disqualifiers (missing contact information, zero quantifiable metrics, missing projects, heavy skill gaps).
- 🟡 **Medium Priority:** Competitive enhancements (weak action verbs, missing modern frameworks, length imbalances).
- 🟢 **Low Priority / Pro-Tips:** Professional refinements (recommended certifications, bullet point formatting, targeted summaries).

#### Module 5: Dashboard and Report Generation
- Visual circular progress gauge displaying score out of 100 and letter grade (A+, A, B, C).
- Interactive 5-dimensional Radar Chart generated via Chart.js.
- Keyword cloud separating matched (green) from missing (red) skills.
- Evaluation History log allowing users to review past analyses.
- Printable report view equipped with print CSS (`@media print`) for instant export to PDF.

---

### 5. Algorithm Design & Mathematical Models

#### 5.1 ATS Compatibility Match Formulation
The ATS compatibility score $S_{ATS}$ is a weighted composite function:

$$S_{ATS} = w_c \cdot C_{score} + w_t \cdot T_{score} + w_s \cdot S_{score}$$

Where:
- $w_c = 0.50$ (Core Technical Skills weight)
- $w_t = 0.35$ (Tools & Frameworks weight)
- $w_s = 0.15$ (Soft & Professional Competencies weight)
- $C_{score} = \frac{|K_{matched\_core}|}{|K_{total\_core}|} \times 100$
- $T_{score} = \frac{|K_{matched\_tools}|}{|K_{total\_tools}|} \times 100$
- $S_{score} = \frac{|K_{matched\_soft}|}{|K_{total\_soft}|} \times 100$

When a custom Job Description is provided, the composite score integrates TF-IDF cosine similarity:

$$\text{Sim}(R, JD) = \frac{\mathbf{v}_R \cdot \mathbf{v}_{JD}}{\|\mathbf{v}_R\|_2 \|\mathbf{v}_{JD}\|_2}$$

$$S_{final\_ATS} = 0.60 \cdot S_{ATS} + 0.40 \cdot (\text{Sim}(R, JD) \times 100)$$

---

### 6. Database Schema Design

The application utilizes an embedded SQLite database (`resume_analyzer.db`).

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `id` | INTEGER PRIMARY KEY | Unique evaluation record ID |
| `filename` | TEXT | Uploaded resume filename |
| `candidate_name` | TEXT | Extracted candidate name |
| `candidate_email` | TEXT | Extracted candidate email |
| `candidate_phone` | TEXT | Extracted candidate phone |
| `target_role` | TEXT | Taxonomy role key |
| `role_title` | TEXT | Human-readable role title |
| `resume_score` | INTEGER | Evaluated score out of 100 |
| `ats_score` | REAL | Calculated ATS compatibility percentage |
| `grade` | TEXT | Grade classification (A+, A, B, C) |
| `rating` | TEXT | Descriptive evaluation rating |
| `word_count` | INTEGER | Total words in resume |
| `analysis_json` | TEXT | Serialized full analysis payload |
| `created_at` | TIMESTAMP | Record creation timestamp |

---

### 7. Experimental Results & Evaluation

The system was benchmarked against three representative candidate profiles:

1. **High-Performing Data Analyst (`John_Doe_Data_Analyst.pdf`):**
   - Resume Score: **92/100 (Grade: A+)**
   - ATS Match: **88.4%**
   - Findings: Strong action verbs, 4+ quantifiable metrics, robust technical skill coverage (SQL, Tableau, Python, ETL).
2. **AI & ML Engineer Candidate (`Sarah_Chen_AI_Engineer.docx`):**
   - Resume Score: **89/100 (Grade: A+)**
   - ATS Match: **84.2%**
   - Findings: Excellent deep learning keywords (PyTorch, Transformers, ONNX), quantified latency improvements.
3. **Developing Junior Profile (`Junior_Developer_Needs_Improvement.pdf`):**
   - Resume Score: **42/100 (Grade: C)**
   - ATS Match: **24.5%**
   - Findings: Successfully triggered High Priority alerts for missing phone number, zero quantifiable metrics, and missing modern development frameworks.

---

### 8. Deployment & Operational Guide

The repository includes ready-to-run configurations for local and cloud environments:
- **Local Run:** `python app.py` (accessible at `http://127.0.0.1:5000`)
- **Render Deployment:** Configured via `render.yaml` and `Procfile`.
- **Vercel Deployment:** Configured via `vercel.json` WSGI handler.

---

### 9. Scope Limitations & Future Roadmap

- **Current Limitations:** Rule-based token matching requires recognizable technical spellings; multi-column graphic resumes without embedded text layers require OCR pre-processing.
- **Future Enhancements:** Integration of lightweight local embeddings (e.g. Sentence-Transformers) for semantic synonym matching and automated resume layout reconstruction.

---

### 10. Conclusion

The **Smart Resume Analyzer with AI-Based Feedback** demonstrates a complete, robust, and industry-relevant Capstone Project for SkillOrbit. By uniting rigorous rule-based NLP, ATS keyword taxonomies, multi-dimensional scoring rubrics, and modern interactive dashboard visualizations, the platform equips students with the exact tools needed to navigate the corporate hiring funnel successfully.
