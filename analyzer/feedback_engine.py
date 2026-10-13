"""
Module 4: Smart Feedback System
Generates rule-based, prioritized, actionable suggestions based on resume analysis:
- Skill gaps for target job role
- Impact quantification and action verb suggestions
- Section structure & completeness improvements
- Contact & professional presence recommendations
- Formatting, length, and readability advice
"""

from typing import Dict, Any, List

def generate_feedback(
    parsed_data: Dict[str, Any],
    score_data: Dict[str, Any],
    ats_data: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """
    Synthesizes parsed resume data, rubric score, and ATS match data to produce
    prioritized, highly actionable feedback items (HIGH, MEDIUM, LOW priority).
    """
    feedback_items = []
    
    sections = parsed_data.get("sections", {})
    contact = parsed_data.get("contact_info", {})
    word_count = parsed_data.get("word_count", 0)
    bullet_count = parsed_data.get("bullet_count", 0)
    sub_scores = score_data.get("sub_scores", {})
    impact_stats = sub_scores.get("impact", {})
    role_title = ats_data.get("role_title", "Target Role")
    missing_core = ats_data.get("core_skills_stats", {}).get("missing", [])
    missing_tools = ats_data.get("tools_stats", {}).get("missing", [])
    recommended_certs = ats_data.get("recommended_certifications", [])
    
    # -------------------------------------------------------------
    # 1. HIGH PRIORITY FEEDBACK (Critical Structural & Skill Gaps)
    # -------------------------------------------------------------
    
    # Missing Contact Info
    if not contact.get("email"):
        feedback_items.append({
            "category": "Contact Information",
            "priority": "HIGH",
            "badge_color": "danger",
            "title": "Missing Contact Email Address",
            "message": "No valid email address was detected in your resume header.",
            "action_item": "Add a professional email address (e.g. firstname.lastname@email.com) at the very top of your resume."
        })
        
    if not contact.get("phone"):
        feedback_items.append({
            "category": "Contact Information",
            "priority": "HIGH",
            "badge_color": "danger",
            "title": "Missing Contact Phone Number",
            "message": "Recruiters and automated ATS parsers require a valid direct contact number.",
            "action_item": "Include your phone number formatted with country code (e.g., +1 (555) 012-3456 or +91 98765 43210)."
        })

    # Missing Projects Section
    if not sections.get("projects") and "projects" not in parsed_data.get("detected_sections", []):
        feedback_items.append({
            "category": "Structure & Completeness",
            "priority": "HIGH",
            "badge_color": "danger",
            "title": "Missing Dedicated Projects Section",
            "message": "Projects are the #1 evidence of hands-on technical competence for student and early-career resumes.",
            "action_item": "Add a 'Technical Projects' section with 2-3 substantial projects detailing tech stack, architecture, and live links."
        })
        
    # Missing Core Skills for Selected Role
    if missing_core and len(missing_core) > 2:
        top_missing = missing_core[:4]
        skills_str = ", ".join([f"'{s.title()}'" for s in top_missing])
        feedback_items.append({
            "category": "Technical Skill Gap",
            "priority": "HIGH",
            "badge_color": "danger",
            "title": f"Key Skills Missing for {role_title}",
            "message": f"Industry standards for {role_title} require proficiencies like: {skills_str}.",
            "action_item": f"If you have hands-on experience, prominently highlight {skills_str} in both your Skills section and project bullet points."
        })
        
    # Low Quantifiable Metrics
    if impact_stats.get("metrics_count", 0) == 0:
        feedback_items.append({
            "category": "Impact & Metrics",
            "priority": "HIGH",
            "badge_color": "danger",
            "title": "Zero Quantifiable Results Detected",
            "message": "Your resume describes tasks rather than measurable business or technical outcomes.",
            "action_item": "Incorporate the Google XYZ formula: 'Accomplished [X], as measured by [Y]%, by doing [Z]' (e.g. 'Improved query latency by 35%')."
        })

    # -------------------------------------------------------------
    # 2. MEDIUM PRIORITY FEEDBACK (Competitive Enhancements)
    # -------------------------------------------------------------

    # Missing Tools & Frameworks
    if missing_tools:
        top_tools = missing_tools[:4]
        tools_str = ", ".join([f"'{t.title()}'" for t in top_tools])
        feedback_items.append({
            "category": "Tools & Technologies",
            "priority": "MEDIUM",
            "badge_color": "warning",
            "title": f"Incorporate Industry Standard Tools ({tools_str})",
            "message": f"Recruiters screen for modern toolchains relevant to {role_title}.",
            "action_item": f"Mention your usage of relevant tools such as {tools_str} in project or internship descriptions."
        })

    # Weak Action Verbs
    if impact_stats.get("action_verbs_count", 0) < 5:
        feedback_items.append({
            "category": "Action Verbs & Phrasing",
            "priority": "MEDIUM",
            "badge_color": "warning",
            "title": "Low Frequency of Strong Action Verbs",
            "message": "Passive phrasing like 'responsible for' or 'helped with' weakens your perceived ownership.",
            "action_item": "Start bullet points with high-impact power verbs: Spearheaded, Architected, Engineered, Optimized, Automated, or Deployed."
        })
        
    # Missing LinkedIn or GitHub
    if not contact.get("linkedin") and not contact.get("github"):
        feedback_items.append({
            "category": "Professional Presence",
            "priority": "MEDIUM",
            "badge_color": "warning",
            "title": "Add LinkedIn and GitHub Profiles",
            "message": "90%+ of modern technical recruiters check candidates' LinkedIn profiles and code repositories.",
            "action_item": "Add your hyperlinked LinkedIn profile URL and GitHub profile link to the header contact line."
        })
        
    # Resume Length Imbalance
    if word_count < 300:
        feedback_items.append({
            "category": "Formatting & Length",
            "priority": "MEDIUM",
            "badge_color": "warning",
            "title": "Resume Content is Too Brief",
            "message": f"Your resume contains only ~{word_count} words. Ideal length is 400 - 750 words for a solid 1-page resume.",
            "action_item": "Elaborate on your project contributions, system architecture decisions, and academic coursework."
        })
    elif word_count > 950:
        feedback_items.append({
            "category": "Formatting & Length",
            "priority": "MEDIUM",
            "badge_color": "warning",
            "title": "Resume May Exceed 1-Page Standard",
            "message": f"At {word_count} words, your resume may run into 2 full pages. For college students, a tight 1-page resume is preferred.",
            "action_item": "Condense older or less relevant experiences, trimming bullet points to the top 2-3 most impactful achievements."
        })

    # Missing Experience / Internships Section
    if not sections.get("experience") and "experience" not in parsed_data.get("detected_sections", []):
        feedback_items.append({
            "category": "Career Experience",
            "priority": "MEDIUM",
            "badge_color": "warning",
            "title": "Add Internship or Practical Experience Section",
            "message": "Real-world exposure or freelance work significantly strengthens your hiring probability.",
            "action_item": "If you have completed internships, volunteer technical work, or open-source contributions, add a distinct 'Experience' section."
        })

    # -------------------------------------------------------------
    # 3. LOW PRIORITY / PRO-TIPS (Polish & ATS Compliance)
    # -------------------------------------------------------------

    # Recommended Certifications
    if recommended_certs:
        top_cert = recommended_certs[0]
        feedback_items.append({
            "category": "Certifications & Credentials",
            "priority": "LOW",
            "badge_color": "info",
            "title": f"Boost Credibility with Certifications ({top_cert})",
            "message": f"Acquiring recognized credentials such as {top_cert} can validate your skillset to prospective employers.",
            "action_item": "Consider completing relevant verified industry certifications to complement your academic degree."
        })

    # Formatting & Bullet Points
    if bullet_count < 4:
        feedback_items.append({
            "category": "ATS Readability",
            "priority": "LOW",
            "badge_color": "info",
            "title": "Use Bullet Points Instead of Dense Paragraphs",
            "message": "ATS parsers and human recruiters scan resumes in 6-8 seconds; bullet points improve parseability.",
            "action_item": "Format all project and experience descriptions into concise, 1-2 line bullet points."
        })

    # Summary Statement
    if not sections.get("summary") and "summary" not in parsed_data.get("detected_sections", []):
        feedback_items.append({
            "category": "Resume Structure",
            "priority": "LOW",
            "badge_color": "info",
            "title": "Include a Targeted 2-Line Professional Summary",
            "message": "A targeted summary immediately frames your qualifications and career goal for the recruiter.",
            "action_item": f"Add a 2-line summary at the top summarizing your background, key technical strengths, and aspiration as an aspiring {role_title}."
        })

    return feedback_items
