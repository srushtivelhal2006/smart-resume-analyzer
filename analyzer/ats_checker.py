"""
Module 3: ATS Keyword Checker
Compares resume keywords against industry-required keywords for target roles
or custom job descriptions, calculating ATS compatibility score and skill gaps.
"""

import re
from typing import Dict, Any, List, Set, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .role_taxonomy import ROLE_TAXONOMY

def normalize_text(text: str) -> str:
    """Normalizes text for NLP comparison."""
    text = text.lower()
    text = re.sub(r'[\r\n\t]+', ' ', text)
    text = re.sub(r'[^a-z0-9\.\+#\/\s\-]', ' ', text)
    return text

def check_keyword_present(keyword: str, text: str) -> bool:
    """
    Checks if a skill keyword is present in text using boundary-safe regex,
    handling special characters like C++, C#, .NET, Node.js.
    """
    kw_clean = keyword.lower().strip()
    
    # Handle special technology names
    if kw_clean == "c++":
        return bool(re.search(r'\bc\+\+\b', text))
    if kw_clean == "c#":
        return bool(re.search(r'\bc#\b', text))
    if kw_clean == ".net":
        return bool(re.search(r'(?:\.net|\bdotnet\b)', text))
    if kw_clean == "r":
        return bool(re.search(r'\b(?:r\s+programming|r\s+language|r\s+studio|cran|in\s+r\b)', text))
        
    # Standard keyword pattern
    escaped_kw = re.escape(kw_clean)
    escaped_kw = escaped_kw.replace(r'\-', r'[\s\-]')
    escaped_kw = escaped_kw.replace(r'\ ', r'[\s\-]')
    
    pattern = rf'(?:^|[\s,;:\(\)\[\]\/\.\-\*]){escaped_kw}(?:$|[\s,;:\(\)\[\]\/\.\-\*])'
    return bool(re.search(pattern, text, re.IGNORECASE))

def calculate_ats_match(resume_text: str, role_key: str, custom_jd: str = "") -> Dict[str, Any]:
    """
    Evaluates ATS compatibility against a predefined target role or custom job description.
    Uses industry-calibrated benchmarks for realistic scoring.
    """
    norm_resume = normalize_text(resume_text)
    
    # Check if role exists in taxonomy
    if role_key in ROLE_TAXONOMY:
        role_data = ROLE_TAXONOMY[role_key]
        core_skills = role_data["core_skills"]
        tools_frameworks = role_data["tools_frameworks"]
        soft_skills = role_data["soft_skills"]
        role_title = role_data["title"]
        certifications = role_data.get("recommended_certifications", [])
    else:
        role_key = "software_engineer"
        role_data = ROLE_TAXONOMY["software_engineer"]
        core_skills = role_data["core_skills"]
        tools_frameworks = role_data["tools_frameworks"]
        soft_skills = role_data["soft_skills"]
        role_title = role_data["title"]
        certifications = role_data.get("recommended_certifications", [])
        
    # Match Core Skills
    matched_core = [s for s in core_skills if check_keyword_present(s, norm_resume)]
    missing_core = [s for s in core_skills if s not in matched_core]
    
    # Match Tools & Frameworks
    matched_tools = [t for t in tools_frameworks if check_keyword_present(t, norm_resume)]
    missing_tools = [t for t in tools_frameworks if t not in matched_tools]
    
    # Match Soft Skills
    matched_soft = [ss for ss in soft_skills if check_keyword_present(ss, norm_resume)]
    missing_soft = [ss for ss in soft_skills if ss not in matched_soft]
    
    # Industry-Calibrated Benchmarks:
    # A candidate is expected to know a solid subset (e.g., 6 core skills, 6 tools, 2 soft skills)
    target_core_benchmark = max(4, min(7, len(core_skills) // 2))
    target_tools_benchmark = max(4, min(6, len(tools_frameworks) // 2))
    target_soft_benchmark = 2
    
    core_score = min(100.0, (len(matched_core) / target_core_benchmark) * 100.0)
    tools_score = min(100.0, (len(matched_tools) / target_tools_benchmark) * 100.0)
    soft_score = min(100.0, (len(matched_soft) / target_soft_benchmark) * 100.0) if matched_soft else 35.0
    
    # Raw coverage percentages for dashboard display
    raw_core_pct = round((len(matched_core) / max(1, len(core_skills))) * 100, 1)
    raw_tools_pct = round((len(matched_tools) / max(1, len(tools_frameworks))) * 100, 1)
    raw_soft_pct = round((len(matched_soft) / max(1, len(soft_skills))) * 100, 1)
    
    # Weighted ATS score (Core: 50%, Tools: 35%, Soft: 15%)
    weighted_score = (0.50 * core_score) + (0.35 * tools_score) + (0.15 * soft_score)
    
    # If custom job description is provided, compute TF-IDF cosine similarity
    tfidf_score = 0.0
    if custom_jd and len(custom_jd.strip()) > 30:
        try:
            norm_jd = normalize_text(custom_jd)
            vectorizer = TfidfVectorizer(stop_words='english', max_features=500)
            tfidf_matrix = vectorizer.fit_transform([norm_resume, norm_jd])
            sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            tfidf_score = round(float(sim) * 100, 1)
            # Blend weighted keyword match with TF-IDF JD match (60% keyword + 40% TF-IDF)
            weighted_score = (0.60 * weighted_score) + (0.40 * tfidf_score)
        except Exception as e:
            print(f"TF-IDF similarity calculation error: {e}")
            
    ats_score = round(max(5.0, min(98.0, weighted_score)), 1)
    
    # Status rating
    if ats_score >= 80:
        match_status = "High Match (ATS Optimized)"
        badge_class = "success"
    elif ats_score >= 65:
        match_status = "Moderate Match (Competitive)"
        badge_class = "primary"
    elif ats_score >= 45:
        match_status = "Low Match (Skill Gaps Detected)"
        badge_class = "warning"
    else:
        match_status = "Poor Match (Requires Major Keywords Update)"
        badge_class = "danger"
        
    all_matched = matched_core + matched_tools + matched_soft
    all_missing = missing_core + missing_tools + missing_soft
    
    return {
        "role_key": role_key,
        "role_title": role_title,
        "ats_score": ats_score,
        "match_status": match_status,
        "badge_class": badge_class,
        "core_skills_stats": {
            "matched_count": len(matched_core),
            "total_count": len(core_skills),
            "percentage": raw_core_pct,
            "matched": matched_core,
            "missing": missing_core
        },
        "tools_stats": {
            "matched_count": len(matched_tools),
            "total_count": len(tools_frameworks),
            "percentage": raw_tools_pct,
            "matched": matched_tools,
            "missing": missing_tools
        },
        "soft_skills_stats": {
            "matched_count": len(matched_soft),
            "total_count": len(soft_skills),
            "percentage": raw_soft_pct,
            "matched": matched_soft,
            "missing": missing_soft
        },
        "all_matched_skills": all_matched,
        "all_missing_skills": all_missing,
        "recommended_certifications": certifications,
        "tfidf_score": tfidf_score
    }
