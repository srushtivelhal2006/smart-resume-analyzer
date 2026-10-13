"""
Module 2: Resume Score Analyzer
Calculates a transparent, rule-based resume score out of 100 based on predefined parameters:
- Resume structure
- Skills section
- Education details
- Projects section
- Contact information
- Resume completeness & quantifiable impact
"""

import re
from typing import Dict, Any, List
from .role_taxonomy import POWER_ACTION_VERBS

def find_action_verbs(text: str) -> List[str]:
    """Finds occurrences of strong action verbs in resume text."""
    lower_text = text.lower()
    words = re.findall(r'\b[a-z\-]+\b', lower_text)
    matched_verbs = set(words).intersection(POWER_ACTION_VERBS)
    return sorted(list(matched_verbs))

def find_quantifiable_metrics(text: str) -> List[str]:
    """
    Finds quantifiable metrics indicating measurable impact:
    e.g. percentages (25%), dollar amounts ($50k), numbers with units or metrics.
    """
    patterns = [
        r'\b\d+(?:\.\d+)?%',                      # 20%, 99.5%
        r'\$\s*\d+(?:,\d+)*(?:\.\d+)?[kKmMbB]?',   # $5,000, $50k
        r'\b\d+(?:,\d+)*\s*(?:\+|plus)?\s*(?:users|clients|customers|requests|queries|downloads|records|lines|percent|faster|reduction|increase|gain)', # 500+ users
        r'\b(?:reduced|increased|improved|boosted|grew|scaled)\s+[a-zA-Z\s]{1,20}?\bby\s+\d+(?:\.\d+)?%?'
    ]
    matches = []
    for pattern in patterns:
        found = re.findall(pattern, text, re.IGNORECASE)
        for f in found:
            if isinstance(f, str) and f.strip():
                matches.append(f.strip())
    return list(set(matches))

def calculate_resume_score(parsed_data: Dict[str, Any], matched_skills_count: int = 0) -> Dict[str, Any]:
    """
    Evaluates resume out of 100 points based on predefined parameters.
    Returns overall score, sub-scores, metrics found, and status rating.
    """
    text = parsed_data.get("raw_text", "")
    sections = parsed_data.get("sections", {})
    contact = parsed_data.get("contact_info", {})
    word_count = parsed_data.get("word_count", 0)
    bullet_count = parsed_data.get("bullet_count", 0)
    
    # 1. Structure & Completeness (Max: 25 pts)
    structure_score = 0
    structure_breakdown = {}
    
    # Education present
    edu_present = bool(sections.get("education") or "education" in parsed_data.get("detected_sections", []))
    structure_breakdown["education"] = 5 if edu_present else 0
    structure_score += structure_breakdown["education"]
    
    # Skills section present
    skills_present = bool(sections.get("skills") or "skills" in parsed_data.get("detected_sections", []))
    structure_breakdown["skills_section"] = 5 if skills_present else 0
    structure_score += structure_breakdown["skills_section"]
    
    # Projects present
    projects_present = bool(sections.get("projects") or "projects" in parsed_data.get("detected_sections", []))
    structure_breakdown["projects"] = 5 if projects_present else 0
    structure_score += structure_breakdown["projects"]
    
    # Experience / Internships present
    exp_present = bool(sections.get("experience") or "experience" in parsed_data.get("detected_sections", []))
    structure_breakdown["experience"] = 5 if exp_present else 0
    structure_score += structure_breakdown["experience"]
    
    # Summary / Objective present
    summary_present = bool(sections.get("summary") or "summary" in parsed_data.get("detected_sections", []))
    structure_breakdown["summary"] = 5 if summary_present else 0
    structure_score += structure_breakdown["summary"]
    
    # 2. Contact Information (Max: 15 pts)
    contact_score = 0
    contact_breakdown = {}
    
    # Name
    has_name = bool(contact.get("name"))
    contact_breakdown["name"] = 3 if has_name else 0
    contact_score += contact_breakdown["name"]
    
    # Email
    has_email = bool(contact.get("email"))
    contact_breakdown["email"] = 4 if has_email else 0
    contact_score += contact_breakdown["email"]
    
    # Phone
    has_phone = bool(contact.get("phone"))
    contact_breakdown["phone"] = 4 if has_phone else 0
    contact_score += contact_breakdown["phone"]
    
    # LinkedIn / GitHub Links
    has_links = bool(contact.get("linkedin") or contact.get("github"))
    contact_breakdown["professional_links"] = 4 if has_links else 0
    contact_score += contact_breakdown["professional_links"]
    
    # 3. Action Verbs & Impact Quantification (Max: 25 pts)
    action_verbs = find_action_verbs(text)
    metrics = find_quantifiable_metrics(text)
    
    # Action verbs score (Max: 15)
    if len(action_verbs) >= 8:
        verbs_score = 15
    elif len(action_verbs) >= 5:
        verbs_score = 10
    elif len(action_verbs) >= 2:
        verbs_score = 5
    else:
        verbs_score = 1
        
    # Metrics score (Max: 10)
    if len(metrics) >= 4:
        metrics_score = 10
    elif len(metrics) >= 2:
        metrics_score = 7
    elif len(metrics) >= 1:
        metrics_score = 4
    else:
        metrics_score = 0
        
    impact_score = verbs_score + metrics_score
    
    # 4. Technical Skills Breadth (Max: 20 pts)
    # Based on recognized skills matched or found
    if matched_skills_count >= 12:
        skills_score = 20
    elif matched_skills_count >= 8:
        skills_score = 16
    elif matched_skills_count >= 5:
        skills_score = 12
    elif matched_skills_count >= 2:
        skills_score = 8
    else:
        skills_score = 4
        
    # 5. Length & Formatting Balance (Max: 15 pts)
    formatting_score = 0
    
    # Word count (Max: 10)
    if 350 <= word_count <= 850:
        word_score = 10
    elif 250 <= word_count <= 1100:
        word_score = 6
    else:
        word_score = 3
    formatting_score += word_score
    
    # Bullet points (Max: 5)
    if bullet_count >= 6:
        bullet_score = 5
    elif bullet_count >= 2:
        bullet_score = 3
    else:
        bullet_score = 1
    formatting_score += bullet_score
    
    # Total Score out of 100
    total_score = structure_score + contact_score + impact_score + skills_score + formatting_score
    total_score = max(5, min(100, total_score))
    
    # Grade & Rating
    if total_score >= 88:
        rating = "Excellent (ATS Ready)"
        grade = "A+"
        color_class = "success"
    elif total_score >= 75:
        rating = "Good (Competitive)"
        grade = "A"
        color_class = "primary"
    elif total_score >= 60:
        rating = "Average (Needs Polish)"
        grade = "B"
        color_class = "warning"
    else:
        rating = "Needs Significant Improvement"
        grade = "C"
        color_class = "danger"
        
    return {
        "total_score": total_score,
        "grade": grade,
        "rating": rating,
        "color_class": color_class,
        "sub_scores": {
            "structure": {
                "score": structure_score,
                "max": 25,
                "percentage": round((structure_score / 25) * 100, 1),
                "breakdown": structure_breakdown
            },
            "contact": {
                "score": contact_score,
                "max": 15,
                "percentage": round((contact_score / 15) * 100, 1),
                "breakdown": contact_breakdown
            },
            "impact": {
                "score": impact_score,
                "max": 25,
                "percentage": round((impact_score / 25) * 100, 1),
                "action_verbs_count": len(action_verbs),
                "action_verbs_sample": action_verbs[:10],
                "metrics_count": len(metrics),
                "metrics_sample": metrics[:5]
            },
            "skills": {
                "score": skills_score,
                "max": 20,
                "percentage": round((skills_score / 20) * 100, 1),
                "matched_skills_count": matched_skills_count
            },
            "formatting": {
                "score": formatting_score,
                "max": 15,
                "percentage": round((formatting_score / 15) * 100, 1),
                "word_count": word_count,
                "bullet_count": bullet_count
            }
        }
    }
