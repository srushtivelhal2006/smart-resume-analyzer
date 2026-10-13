"""
Capstone Presentation Deck Generator Script
Uses python-pptx to generate a polished, professional 10-slide PowerPoint (.pptx)
presentation for the SkillOrbit AI Capstone Project evaluation.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(BASE_DIR, "Smart_Resume_Analyzer_Presentation.pptx")

def apply_text_styling(shape, title_text, bullet_items, subtitle=""):
    """Applies clean typography and colors to presentation slides."""
    tf = shape.text_frame
    tf.word_wrap = True
    tf.clear()
    
    # Title
    p_title = tf.paragraphs[0]
    p_title.text = title_text
    p_title.font.bold = True
    p_title.font.size = Pt(28)
    p_title.font.color.rgb = RGBColor(37, 99, 235)  # Royal Blue
    p_title.space_after = Pt(14)
    
    if subtitle:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.italic = True
        p_sub.font.size = Pt(14)
        p_sub.font.color.rgb = RGBColor(100, 116, 139)
        p_sub.space_after = Pt(14)
        
    for item in bullet_items:
        p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(15)
        p.font.color.rgb = RGBColor(30, 41, 59)
        p.space_after = Pt(8)

def generate_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)  # 16:9 Widescreen
    prs.slide_height = Inches(7.5)
    
    blank_layout = prs.slide_layouts[6]
    
    slides_data = [
        # Slide 1: Title
        {
            "title": "Smart Resume Analyzer with AI-Based Feedback",
            "subtitle": "Artificial Intelligence Capstone Project | Platform: SkillOrbit | Track: HR-Tech & ATS Intelligence",
            "bullets": [
                "Individual Capstone Submission: Comprehensive AI-Driven Career Assistant",
                "Technology Stack: Python Flask, Rule-Based AI/NLP, Scikit-learn, SQLite, Bootstrap 5",
                "Author / Candidate: Srushti (SkillOrbit AI Intern)",
                "Submission Deadline: October 2026"
            ]
        },
        # Slide 2: Project Overview & Objectives
        {
            "title": "Project Overview & Core Objectives",
            "subtitle": "Bridging student resume development with corporate ATS hiring pipelines",
            "bullets": [
                "Automate resume ingestion for PDF and DOCX documents with robust text parsing.",
                "Implement a transparent 100-point rubric assessing structure, impact, and skills.",
                "Deliver role-based ATS keyword matching across high-demand tech domains.",
                "Provide prioritized, actionable recommendations (High, Medium, Low priority).",
                "Present analytics via an interactive web dashboard with radar charts & PDF reporting."
            ]
        },
        # Slide 3: Problem Statement
        {
            "title": "Problem Statement & Industry Context",
            "subtitle": "Over 75% of job applicant resumes are filtered out before reaching human recruiters",
            "bullets": [
                "Lack of ATS Visibility: Students format resumes without knowing ATS keyword parser mechanics.",
                "Missing Industry Keywords: Critical hard skills and frameworks are omitted or unindexed.",
                "Unquantified Achievements: Experiences lack measurable metrics and high-impact action verbs.",
                "Unparseable Formatting: Tables, graphics, or missing headings cause parsing drop-offs.",
                "Solution: An accessible, privacy-friendly AI tool providing instant, guided optimization."
            ]
        },
        # Slide 4: System Architecture & Workflow
        {
            "title": "System Architecture & Processing Pipeline",
            "subtitle": "End-to-end modular pipeline ensuring high throughput and accuracy",
            "bullets": [
                "Step 1: Ingestion & Parsing (pypdf & python-docx extract text, contact info, and sections).",
                "Step 2: ATS Keyword Matching (Regex & TF-IDF match keywords against curated taxonomy).",
                "Step 3: 100-Point Scoring Engine (Evaluates completeness, impact verbs, metrics, and depth).",
                "Step 4: Smart Feedback Engine (Generates prioritized, contextual suggestions).",
                "Step 5: Interactive Dashboard & Storage (Renders Chart.js visuals, exports PDF, persists SQLite)."
            ]
        },
        # Slide 5: Module 1 & 2: Parsing & Rubric Scoring
        {
            "title": "Module 1 & 2: Resume Ingestion & 100-Point Rubric",
            "subtitle": "Multi-parameter evaluation model with transparent scoring criteria",
            "bullets": [
                "Structure & Completeness (25 pts): Validates Summary, Education, Experience, Skills, Projects.",
                "Action Verbs & Impact Quantification (25 pts): Evaluates power verbs and numerical KPIs (%, $, metrics).",
                "Technical Skills Breadth (20 pts): Measures volume and density of recognized technical capabilities.",
                "Contact & Professional Links (15 pts): Verifies name, email, phone, and LinkedIn/GitHub links.",
                "Formatting & Length Balance (15 pts): Analyzes optimal word counts (350-850 words) and bullet points."
            ]
        },
        # Slide 6: Module 3: ATS Keyword Checker
        {
            "title": "Module 3: ATS Keyword Checker & Taxonomy",
            "subtitle": "Role-specific benchmarking against industry standards",
            "bullets": [
                "Supported Core Domains: Data Analyst, Web Developer, AI/ML Engineer, Cloud/DevOps, Software Engineer.",
                "Dual-Level Taxonomy: Distinguishes between Core Technical Skills, Tools/Frameworks, and Soft Skills.",
                "Custom Job Description Support: Calculates TF-IDF cosine similarity for any user-pasted job posting.",
                "Visual Gap Detection: Instantly separates matched keywords (green) from missing keywords (red)."
            ]
        },
        # Slide 7: Module 4: Smart Feedback Engine
        {
            "title": "Module 4: Smart AI Feedback System",
            "subtitle": "Actionable, prioritized feedback engineered to maximize interview callbacks",
            "bullets": [
                "High Priority (Critical): Missing essential contact details, zero quantifiable KPIs, missing projects.",
                "Medium Priority (Competitive): Missing modern framework tools, low action verb count, length adjustments.",
                "Low Priority (Polish): Adding verified industry certifications, bullet formatting, targeted professional summary.",
                "XYZ Formula Guidance: Trains users on Google's formula: 'Accomplished [X], measured by [Y], by doing [Z]'."
            ]
        },
        # Slide 8: Module 5: Interactive Dashboard & Reports
        {
            "title": "Module 5: Interactive Dashboard & PDF Export",
            "subtitle": "Modern, intuitive UI designed with Bootstrap 5 and Chart.js",
            "bullets": [
                "Circular Score Gauge: Real-time visual representation of overall resume health and letter grade.",
                "5-Axis Competency Radar Chart: Compares candidate performance against ideal industry benchmark.",
                "Keyword Cloud Badges: Dynamic filtering for Matched vs Missing skills.",
                "Printable Formal Evaluation Report: Clean print-to-PDF stylesheet for submission and sharing.",
                "Evaluation History Log: SQLite database persists candidate results for progress tracking."
            ]
        },
        # Slide 9: Tech Stack & Scope Adherence
        {
            "title": "Technology Stack & Scope Adherence",
            "subtitle": "Adhering strictly to SkillOrbit guidelines (No over-engineered LLM training)",
            "bullets": [
                "Backend Framework: Python 3 Flask (RESTful routing, file handling, session state).",
                "NLP & AI Logic: Rule-based AI, Regex tokenization, Scikit-learn TF-IDF, Cosine Similarity.",
                "Data Persistence: Lightweight, serverless SQLite relational database.",
                "Frontend Stack: HTML5, CSS3, Bootstrap 5.3, JavaScript, Chart.js 4.",
                "Scope Adherence: Clean, lightweight, low-latency prototype without cloud lock-in."
            ]
        },
        # Slide 10: Conclusion & Deliverables Summary
        {
            "title": "Conclusion & Project Deliverables",
            "subtitle": "Complete Capstone submission package for SkillOrbit evaluation",
            "bullets": [
                "Complete Source Code: Fully documented, modular, and PEP 8 compliant.",
                "Formal Project Report: Comprehensive academic-grade report (Project_Report.md).",
                "PowerPoint Presentation Deck: 10 professional slides with visual structure.",
                "Sample Test Resumes: Pre-built PDF and DOCX test cases for instant evaluator grading.",
                "Demo Video Script & Deployment Blueprint: Production configurations for Render / Vercel."
            ]
        }
    ]
    
    for s_idx, data in enumerate(slides_data):
        slide = prs.slides.add_slide(blank_layout)
        
        # Add a subtle header accent bar
        accent_shape = slide.shapes.add_shape(
            1, Inches(0), Inches(0), Inches(13.333), Inches(0.12)  # MSO_SHAPE.RECTANGLE = 1
        )
        accent_shape.fill.solid()
        accent_shape.fill.fore_color.rgb = RGBColor(37, 99, 235)
        accent_shape.line.fill.background()
        
        # Main content box
        txBox = slide.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.333), Inches(5.8))
        apply_text_styling(txBox, data["title"], data["bullets"], data.get("subtitle", ""))
        
    prs.save(OUTPUT_PATH)
    print(f"Presentation saved successfully to: {OUTPUT_PATH}")

if __name__ == '__main__':
    generate_deck()
