"""
Sample Resume Generator Script
Generates realistic sample resumes in PDF and DOCX formats for evaluator testing:
1. John_Doe_Data_Analyst.pdf (Strong Data Analyst profile)
2. Sarah_Chen_AI_Engineer.docx (Strong AI Engineer profile in Word format)
3. Alex_Smith_Junior_Developer.pdf (Developing profile testing feedback triggers)
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from docx import Document

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "sample_resumes")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_pdf_resume(filename: str, name: str, contact: str, summary: str, education: str, skills: str, experience: list, projects: list):
    pdf_path = os.path.join(OUTPUT_DIR, filename)
    doc = SimpleDocTemplate(pdf_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=18, leading=22, textColor=colors.HexColor('#1e293b'), fontName='Helvetica-Bold')
    contact_style = ParagraphStyle('ContactStyle', parent=styles['Normal'], fontSize=9, leading=12, textColor=colors.HexColor('#64748b'))
    section_style = ParagraphStyle('SectionStyle', parent=styles['Heading2'], fontSize=12, leading=15, textColor=colors.HexColor('#2563eb'), fontName='Helvetica-Bold', spaceBefore=8, spaceAfter=4)
    body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=9.5, leading=13, textColor=colors.HexColor('#334155'))
    bullet_style = ParagraphStyle('BulletStyle', parent=styles['Normal'], fontSize=9, leading=12.5, textColor=colors.HexColor('#334155'), leftIndent=12, firstLineIndent=-8)

    story = []
    
    # Header
    story.append(Paragraph(name, title_style))
    story.append(Paragraph(contact, contact_style))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=2, spaceAfter=6))
    
    # Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", section_style))
    story.append(Paragraph(summary, body_style))
    story.append(Spacer(1, 4))
    
    # Education
    story.append(Paragraph("EDUCATION", section_style))
    story.append(Paragraph(education, body_style))
    story.append(Spacer(1, 4))
    
    # Skills
    story.append(Paragraph("TECHNICAL SKILLS", section_style))
    story.append(Paragraph(skills, body_style))
    story.append(Spacer(1, 4))
    
    # Experience
    if experience:
        story.append(Paragraph("PROFESSIONAL EXPERIENCE", section_style))
        for item in experience:
            story.append(Paragraph(f"<b>{item['role']}</b> | {item['company']} ({item['duration']})", body_style))
            for b in item['bullets']:
                story.append(Paragraph(f"• {b}", bullet_style))
            story.append(Spacer(1, 3))
            
    # Projects
    if projects:
        story.append(Paragraph("KEY PROJECTS", section_style))
        for p in projects:
            story.append(Paragraph(f"<b>{p['title']}</b> | <i>{p['tech']}</i>", body_style))
            for b in p['bullets']:
                story.append(Paragraph(f"• {b}", bullet_style))
            story.append(Spacer(1, 3))

    doc.build(story)
    print(f"Generated PDF: {pdf_path}")

def generate_sample_1():
    """Generates strong Data Analyst PDF resume."""
    generate_pdf_resume(
        filename="John_Doe_Data_Analyst.pdf",
        name="John Doe",
        contact="john.doe.analyst@email.com | +1 (555) 349-2810 | linkedin.com/in/johndoe-analytics | github.com/johndoe-data",
        summary="Results-oriented Data Analyst with 2+ years of hands-on experience in SQL, Python, Tableau, and business intelligence. Proven track record in optimizing data pipelines, delivering automated KPI dashboards, and extracting statistical insights to accelerate business growth.",
        education="<b>Bachelor of Science in Computer Science & Statistics</b><br/>State University, 2021 - 2025 | GPA: 3.8/4.0",
        skills="<b>Languages & Databases:</b> SQL, Python, R, PostgreSQL, MySQL, BigQuery<br/><b>Analytics & Tools:</b> Tableau, Power BI, Excel, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, ETL, A/B Testing, Statistics",
        experience=[
            {
                "role": "Data Analyst Intern",
                "company": "Apex Analytics Group",
                "duration": "May 2024 - August 2024",
                "bullets": [
                    "Engineered 12+ automated Tableau dashboards tracking weekly cohort churn, reducing manual reporting overhead by 40%.",
                    "Queried and processed over 1.2M rows of transactional data using PostgreSQL to identify high-value customer drop-off points.",
                    "Collaborated with marketing stakeholders to conduct A/B testing on promotional landing pages, lifting conversion by 18%."
                ]
            }
        ],
        projects=[
            {
                "title": "E-Commerce Customer Segmentation & Lifetime Value Engine",
                "tech": "Python, SQL, Scikit-learn, Tableau",
                "bullets": [
                    "Developed an RFM segmentation model categorizing 50,000+ retail customer records to personalize email marketing campaigns.",
                    "Visualized key customer acquisition cost (CAC) metrics in interactive Tableau reports, increasing campaign ROI by 24%.",
                    "Automated data extraction and cleansing pipelines using Python Pandas and PostgreSQL scheduled cron jobs."
                ]
            },
            {
                "title": "Supply Chain Inventory Forecasting System",
                "tech": "Python, Statsmodels, Pandas, Power BI",
                "bullets": [
                    "Built time-series forecasting models to predict warehouse component demand with 92% historical accuracy.",
                    "Decreased projected stockout incidents by 28% across 4 regional distribution fulfillment hubs."
                ]
            }
        ]
    )

def generate_sample_2():
    """Generates strong AI Engineer resume in Word (.docx) format."""
    docx_path = os.path.join(OUTPUT_DIR, "Sarah_Chen_AI_Engineer.docx")
    doc = Document()
    
    # Title
    p_name = doc.add_paragraph()
    run_name = p_name.add_run("Sarah Chen")
    run_name.font.size = 240000  # ~18pt
    run_name.bold = True
    
    p_contact = doc.add_paragraph("sarah.chen.ai@email.com | +1 (555) 782-9012 | linkedin.com/in/sarah-chen-ml | github.com/sarahchen-ai")
    
    # Summary
    doc.add_heading("Professional Summary", level=2)
    doc.add_paragraph(
        "Passionate AI & Machine Learning Engineer specializing in Deep Learning, PyTorch, Natural Language Processing, and Computer Vision. Experienced in developing state-of-the-art transformer pipelines, optimizing model inference latency, and deploying containerized MLOps solutions on cloud platforms."
    )
    
    # Education
    doc.add_heading("Education", level=2)
    doc.add_paragraph("Bachelor of Technology in Artificial Intelligence & Data Science\nMetropolitan Institute of Technology, 2021 - 2025 | Honors")
    
    # Skills
    doc.add_heading("Technical Skills", level=2)
    doc.add_paragraph(
        "Core AI / ML: Python, PyTorch, TensorFlow, Scikit-learn, Deep Learning, Natural Language Processing (NLP), Computer Vision, OpenCV, Hugging Face, Transformers\n"
        "MLOps & Backend: Docker, FastAPI, Flask, MLflow, Git, Linux, CUDA, ONNX, REST API, MongoDB"
    )
    
    # Experience
    doc.add_heading("Professional Experience", level=2)
    doc.add_paragraph("Machine Learning Research Intern | VisionAI Labs (June 2024 - Dec 2024)")
    doc.add_paragraph("• Trained and fine-tuned PyTorch vision transformers for multi-class defect inspection, achieving 96.4% test accuracy.", style='List Bullet')
    doc.add_paragraph("• Optimized model quantization with ONNX Runtime, reducing edge device inference latency by 45%.", style='List Bullet')
    doc.add_paragraph("• Deployed containerized FastAPI endpoints handling over 250+ concurrent image classification requests per second.", style='List Bullet')
    
    # Projects
    doc.add_heading("Key Projects", level=2)
    doc.add_paragraph("Multimodal Medical Document QA System (PyTorch, HuggingFace, FastAPI, Docker)")
    doc.add_paragraph("• Architected a Retrieval-Augmented Generation (RAG) pipeline parsing 15,000+ clinical trial documents with semantic embeddings.", style='List Bullet')
    doc.add_paragraph("• Evaluated model hallucination rates, lowering response error metrics by 32% compared to baseline BM25 search.", style='List Bullet')
    
    doc.save(docx_path)
    print(f"Generated DOCX: {docx_path}")

def generate_sample_3():
    """Generates developing/incomplete resume in PDF format to showcase feedback system."""
    generate_pdf_resume(
        filename="Junior_Developer_Needs_Improvement.pdf",
        name="Alex Smith",
        contact="No phone provided | alex.smith@example.com",
        summary="Looking for a software development entry level role to learn new things and gain good experience in coding.",
        education="B.S. in Computer Science, 2026",
        skills="HTML, CSS, JavaScript, Basic Python",
        experience=[],
        projects=[
            {
                "title": "Simple Calculator Web App",
                "tech": "HTML, CSS, JavaScript",
                "bullets": [
                    "Made a calculator webpage that does addition, subtraction, multiplication, and division.",
                    "Worked on user interface styling."
                ]
            }
        ]
    )

if __name__ == '__main__':
    print("Generating realistic sample resumes...")
    generate_sample_1()
    generate_sample_2()
    generate_sample_3()
    print("All sample resumes generated successfully!")
