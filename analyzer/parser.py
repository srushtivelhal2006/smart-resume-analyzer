"""
Module 1: Resume Upload and Parsing
Handles text extraction from PDF and DOCX files, entity extraction (contact info),
and section segmentation.
"""

import os
import re
from typing import Dict, Any, List
from pypdf import PdfReader
from docx import Document
from .role_taxonomy import STANDARD_SECTIONS

def extract_text_from_pdf(file_path: str) -> str:
    """Extracts raw text from a PDF file using pypdf."""
    text_content = []
    try:
        reader = PdfReader(file_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_content.append(page_text)
    except Exception as e:
        print(f"Error reading PDF {file_path}: {e}")
    return "\n".join(text_content)

def extract_text_from_docx(file_path: str) -> str:
    """Extracts raw text from a DOCX file using python-docx."""
    text_content = []
    try:
        doc = Document(file_path)
        for para in doc.paragraphs:
            if para.text.strip():
                text_content.append(para.text)
        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                if row_text:
                    text_content.append(row_text)
    except Exception as e:
        print(f"Error reading DOCX {file_path}: {e}")
    return "\n".join(text_content)

def extract_contact_info(text: str) -> Dict[str, str]:
    """Extracts email, phone number, LinkedIn, GitHub, and candidate name."""
    contact_data = {
        "name": "",
        "email": "",
        "phone": "",
        "linkedin": "",
        "github": ""
    }
    
    # Email extraction
    email_pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    email_match = re.search(email_pattern, text)
    if email_match:
        contact_data["email"] = email_match.group(0).strip(".,")
    
    # Phone number extraction (supports US, India, International formats)
    phone_pattern = r'(?:(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{2,4}\)?[\s-]?)?\d{3,5}[\s-]?\d{3,5})'
    phone_matches = re.findall(phone_pattern, text)
    for match in phone_matches:
        cleaned = re.sub(r'[\s\-\(\)\+]', '', match)
        if 10 <= len(cleaned) <= 13:
            contact_data["phone"] = match.strip()
            break
            
    # LinkedIn URL extraction
    linkedin_pattern = r'(?:https?:\/\/)?(?:www\.)?linkedin\.com\/(?:in|profile)\/[a-zA-Z0-9_-]+'
    linkedin_match = re.search(linkedin_pattern, text, re.IGNORECASE)
    if linkedin_match:
        contact_data["linkedin"] = linkedin_match.group(0)
    elif "linkedin.com" in text.lower():
        contact_data["linkedin"] = "Present in text"
        
    # GitHub URL extraction
    github_pattern = r'(?:https?:\/\/)?(?:www\.)?github\.com\/[a-zA-Z0-9_-]+'
    github_match = re.search(github_pattern, text, re.IGNORECASE)
    if github_match:
        contact_data["github"] = github_match.group(0)
    elif "github.com" in text.lower():
        contact_data["github"] = "Present in text"
        
    # Name extraction heuristic (first non-empty lines before contact details or headers)
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    for line in lines[:5]:
        # Filter out common false positives
        lower_line = line.lower()
        if any(keyword in lower_line for keyword in ["resume", "curriculum", "vitae", "email", "phone", "http", "@", ".com"]):
            continue
        words = line.split()
        if 1 <= len(words) <= 4 and all(w[0].isupper() for w in words if w and w[0].isalpha()):
            contact_data["name"] = line
            break
            
    if not contact_data["name"] and lines:
        contact_data["name"] = lines[0][:40]

    return contact_data

def segment_sections(text: str) -> Dict[str, str]:
    """
    Splits resume text into standardized semantic sections:
    summary, experience, education, skills, projects, certifications.
    """
    sections = {
        "contact": "",
        "summary": "",
        "experience": "",
        "education": "",
        "skills": "",
        "projects": "",
        "certifications": ""
    }
    
    # Identify header lines
    lines = text.split("\n")
    current_section = "summary"
    section_buffers = {k: [] for k in sections.keys()}
    
    for line in lines:
        stripped = line.strip()
        lower_line = stripped.lower()
        
        # Check if line matches a known section header
        matched_section = None
        if len(stripped.split()) <= 4 and len(stripped) < 40:
            for sec_name, keywords in STANDARD_SECTIONS.items():
                if sec_name == "contact":
                    continue
                for kw in keywords:
                    if kw == lower_line or lower_line.startswith(kw + ":") or lower_line == kw.upper():
                        matched_section = sec_name
                        break
                if matched_section:
                    break
                    
        if matched_section:
            current_section = matched_section
        else:
            section_buffers[current_section].append(stripped)
            
    for sec_name, buffer in section_buffers.items():
        sections[sec_name] = "\n".join(buffer).strip()
        
    return sections

def parse_resume(file_path: str) -> Dict[str, Any]:
    """
    Main entry point for Module 1.
    Parses a resume file (.pdf or .docx) and returns structured analysis data.
    """
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        raw_text = extract_text_from_pdf(file_path)
    elif ext in [".docx", ".doc"]:
        raw_text = extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file format: {ext}. Only PDF and DOCX are supported.")
        
    if not raw_text.strip():
        # Fallback empty structure
        raw_text = "Empty document or text extraction failed."
        
    # Clean text (normalize whitespace)
    cleaned_text = re.sub(r'[ \t]+', ' ', raw_text)
    words = cleaned_text.split()
    word_count = len(words)
    char_count = len(cleaned_text)
    
    # Count bullet points
    bullet_patterns = r'(?:^|\n)\s*(?:[\•\-\*\–\—\>]\s+|\d+\.\s+)'
    bullet_count = len(re.findall(bullet_patterns, raw_text))
    
    contact_info = extract_contact_info(raw_text)
    sections = segment_sections(raw_text)
    
    # Determine which standard sections are present
    detected_sections = []
    for sec, content in sections.items():
        if len(content) > 25:
            detected_sections.append(sec)
            
    return {
        "raw_text": raw_text,
        "clean_text": cleaned_text,
        "word_count": word_count,
        "char_count": char_count,
        "bullet_count": bullet_count,
        "contact_info": contact_info,
        "sections": sections,
        "detected_sections": detected_sections
    }
