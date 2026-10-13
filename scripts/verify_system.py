"""
Verification & Test Suite for Smart Resume Analyzer
Tests parsing, scoring, ATS matching, feedback generation, SQLite storage,
and Flask endpoints across all sample resumes.
"""

import os
import sys

# Ensure project root is in sys.path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

from analyzer import parse_resume, calculate_resume_score, calculate_ats_match, generate_feedback
from database import init_db, save_evaluation, get_evaluation, get_all_evaluations
from app import app

def run_tests():
    print("=" * 60)
    print("RUNNING AUTOMATED VERIFICATION SUITE")
    print("=" * 60)

    # 1. Test PDF Parsing (Sample 1: John Doe Data Analyst)
    pdf_path = os.path.join(BASE_DIR, "sample_resumes", "John_Doe_Data_Analyst.pdf")
    assert os.path.exists(pdf_path), f"File not found: {pdf_path}"
    print(f"\n[1] Testing PDF Parsing: {os.path.basename(pdf_path)}...")
    parsed_pdf = parse_resume(pdf_path)
    assert parsed_pdf["word_count"] > 100, "Word count too low"
    assert parsed_pdf["contact_info"]["name"] != "", "Failed to extract name"
    assert parsed_pdf["contact_info"]["email"] != "", "Failed to extract email"
    print(f"    [OK] Name Extracted: {parsed_pdf['contact_info']['name']}")
    print(f"    [OK] Email Extracted: {parsed_pdf['contact_info']['email']}")
    print(f"    [OK] Word Count: {parsed_pdf['word_count']} words")
    print(f"    [OK] Detected Sections: {parsed_pdf['detected_sections']}")

    # 2. Test DOCX Parsing (Sample 2: Sarah Chen AI Engineer)
    docx_path = os.path.join(BASE_DIR, "sample_resumes", "Sarah_Chen_AI_Engineer.docx")
    assert os.path.exists(docx_path), f"File not found: {docx_path}"
    print(f"\n[2] Testing DOCX Parsing: {os.path.basename(docx_path)}...")
    parsed_docx = parse_resume(docx_path)
    assert parsed_docx["word_count"] > 50, "Word count too low"
    print(f"    [OK] Candidate Name: {parsed_docx['contact_info']['name']}")
    print(f"    [OK] Email Extracted: {parsed_docx['contact_info']['email']}")
    print(f"    [OK] Word Count: {parsed_docx['word_count']} words")

    # 3. Test ATS Keyword Matching (Data Analyst role)
    print(f"\n[3] Testing ATS Keyword Matching on Data Analyst...")
    ats_data = calculate_ats_match(parsed_pdf["raw_text"], "data_analyst")
    print(f"    [OK] ATS Score: {ats_data['ats_score']}% ({ats_data['match_status']})")
    print(f"    [OK] Matched Core Skills: {ats_data['core_skills_stats']['matched']}")
    print(f"    [OK] Matched Tools: {ats_data['tools_stats']['matched']}")
    assert ats_data["ats_score"] > 60, "Expected strong ATS score for good resume"

    # 4. Test Resume Scoring
    print(f"\n[4] Testing 100-Point Scoring Rubric...")
    score_data = calculate_resume_score(parsed_pdf, matched_skills_count=len(ats_data["all_matched_skills"]))
    print(f"    [OK] Total Resume Score: {score_data['total_score']}/100 (Grade: {score_data['grade']}, {score_data['rating']})")
    print(f"    [OK] Sub-Scores: Structure={score_data['sub_scores']['structure']['score']}/25, Impact={score_data['sub_scores']['impact']['score']}/25, Skills={score_data['sub_scores']['skills']['score']}/20")
    assert score_data["total_score"] >= 75, "Expected high score for complete resume"

    # 5. Test Smart Feedback Generation
    print(f"\n[5] Testing Smart Feedback Engine...")
    feedback = generate_feedback(parsed_pdf, score_data, ats_data)
    print(f"    [OK] Total Feedback Items Generated: {len(feedback)}")
    for f in feedback[:2]:
        print(f"      - [{f['priority']}] {f['title']}: {f['action_item'][:60]}...")

    # 6. Test Developing Resume (Triggering High Priority feedback)
    weak_pdf_path = os.path.join(BASE_DIR, "sample_resumes", "Junior_Developer_Needs_Improvement.pdf")
    print(f"\n[6] Testing Developing Resume: {os.path.basename(weak_pdf_path)}...")
    parsed_weak = parse_resume(weak_pdf_path)
    ats_weak = calculate_ats_match(parsed_weak["raw_text"], "web_developer")
    score_weak = calculate_resume_score(parsed_weak, matched_skills_count=len(ats_weak["all_matched_skills"]))
    feedback_weak = generate_feedback(parsed_weak, score_weak, ats_weak)
    print(f"    [OK] Weak Resume Score: {score_weak['total_score']}/100 (Grade: {score_weak['grade']})")
    print(f"    [OK] ATS Match: {ats_weak['ats_score']}%")
    high_priority_items = [f for f in feedback_weak if f['priority'] == 'HIGH']
    print(f"    [OK] High Priority Alerts Triggered: {len(high_priority_items)}")
    assert len(high_priority_items) >= 2, "Expected multiple high-priority feedback triggers"

    # 7. Test SQLite Database Operations
    print(f"\n[7] Testing SQLite Database Persistence...")
    init_db()
    eval_id = save_evaluation(
        filename="John_Doe_Data_Analyst.pdf",
        candidate_name="John Doe",
        candidate_email="john.doe.analyst@email.com",
        candidate_phone="+1 (555) 349-2810",
        target_role="data_analyst",
        role_title="Data Analyst",
        resume_score=score_data["total_score"],
        ats_score=ats_data["ats_score"],
        grade=score_data["grade"],
        rating=score_data["rating"],
        word_count=parsed_pdf["word_count"],
        analysis_data={"parsed": parsed_pdf, "score": score_data, "ats": ats_data, "feedback": feedback}
    )
    print(f"    [OK] Saved Record ID: {eval_id}")
    fetched = get_evaluation(eval_id)
    assert fetched is not None, "Failed to retrieve record"
    assert fetched["candidate_name"] == "John Doe", "Candidate name mismatch"
    all_records = get_all_evaluations()
    print(f"    [OK] Total Records in DB: {len(all_records)}")

    # 8. Test Flask Web Client Routes
    print(f"\n[8] Testing Flask Web Endpoints via Test Client...")
    with app.test_client() as client:
        # Home
        res_home = client.get('/')
        assert res_home.status_code == 200, f"Home page returned {res_home.status_code}"
        print("    [OK] GET / (Home): 200 OK")

        # Dashboard
        res_dash = client.get(f'/dashboard/{eval_id}')
        assert res_dash.status_code == 200, f"Dashboard returned {res_dash.status_code}"
        print(f"    [OK] GET /dashboard/{eval_id}: 200 OK")

        # History
        res_hist = client.get('/history')
        assert res_hist.status_code == 200, f"History returned {res_hist.status_code}"
        print("    [OK] GET /history: 200 OK")

        # Report View
        res_rep = client.get(f'/report/{eval_id}')
        assert res_rep.status_code == 200, f"Report returned {res_rep.status_code}"
        print(f"    [OK] GET /report/{eval_id}: 200 OK")

    print("\n" + "=" * 60)
    print("ALL TESTS PASSED WITH 100% SUCCESS!")
    print("=" * 60)

if __name__ == '__main__':
    run_tests()
