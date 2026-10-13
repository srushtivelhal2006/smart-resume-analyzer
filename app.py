"""
Smart Resume Analyzer with AI-Based Feedback
Main Flask Application Entrypoint
SkillOrbit Artificial Intelligence Capstone Project
"""

import os
import json
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, abort
from werkzeug.utils import secure_filename

from config import Config
from database import init_db, save_evaluation, get_evaluation, get_all_evaluations, delete_evaluation
from analyzer import parse_resume, calculate_resume_score, calculate_ats_match, generate_feedback, ROLE_TAXONOMY

app = Flask(__name__)
app.config.from_object(Config)

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize database schema
init_db()

def allowed_file(filename: str) -> bool:
    """Checks if uploaded file has an allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    """Home landing page with file upload and role selection."""
    roles = [(k, v["title"], v["description"]) for k, v in ROLE_TAXONOMY.items()]
    recent_evals = get_all_evaluations()[:5]
    return render_template('index.html', roles=roles, recent_evals=recent_evals)

@app.route('/upload', methods=['POST'])
def upload_resume():
    """Processes uploaded resume, executes NLP & scoring pipeline, and stores result."""
    if 'resume_file' not in request.files:
        flash('No resume file selected. Please choose a PDF or DOCX file.', 'danger')
        return redirect(url_for('index'))
        
    file = request.files['resume_file']
    if file.filename == '':
        flash('No file selected. Please choose a valid resume document.', 'danger')
        return redirect(url_for('index'))
        
    if not allowed_file(file.filename):
        flash('Invalid file format. Only PDF (.pdf) and Word (.docx) files are supported.', 'danger')
        return redirect(url_for('index'))
        
    target_role = request.form.get('target_role', 'software_engineer')
    custom_jd = request.form.get('custom_jd', '').strip()
    
    # Save file securely
    orig_filename = secure_filename(file.filename)
    unique_prefix = os.urandom(4).hex()
    saved_filename = f"{unique_prefix}_{orig_filename}"
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], saved_filename)
    file.save(file_path)
    
    try:
        # Module 1: Parsing
        parsed_data = parse_resume(file_path)
        
        # Module 3: ATS Keyword Matching
        ats_data = calculate_ats_match(parsed_data["raw_text"], target_role, custom_jd)
        
        # Module 2: Resume Scoring (incorporates skill count from ATS match)
        score_data = calculate_resume_score(parsed_data, matched_skills_count=len(ats_data["all_matched_skills"]))
        
        # Module 4: Smart Feedback
        feedback_items = generate_feedback(parsed_data, score_data, ats_data)
        
        # Aggregate full analysis payload
        full_analysis = {
            "parsed": parsed_data,
            "score": score_data,
            "ats": ats_data,
            "feedback": feedback_items,
            "custom_jd_used": bool(custom_jd)
        }
        
        # Extract candidate metadata for database
        candidate = parsed_data["contact_info"]
        eval_id = save_evaluation(
            filename=orig_filename,
            candidate_name=candidate.get("name", "Anonymous Candidate"),
            candidate_email=candidate.get("email", ""),
            candidate_phone=candidate.get("phone", ""),
            target_role=target_role,
            role_title=ats_data["role_title"],
            resume_score=score_data["total_score"],
            ats_score=ats_data["ats_score"],
            grade=score_data["grade"],
            rating=score_data["rating"],
            word_count=parsed_data["word_count"],
            analysis_data=full_analysis
        )
        
        flash('Resume parsed and analyzed successfully!', 'success')
        return redirect(url_for('dashboard', eval_id=eval_id))
        
    except Exception as e:
        flash(f'An error occurred while analyzing the resume: {str(e)}', 'danger')
        return redirect(url_for('index'))

@app.route('/dashboard/<int:eval_id>')
def dashboard(eval_id: int):
    """Module 5: Displays comprehensive analysis dashboard."""
    record = get_evaluation(eval_id)
    if not record:
        flash('Evaluation record not found.', 'warning')
        return redirect(url_for('index'))
        
    analysis = record["analysis_data"]
    return render_template(
        'dashboard.html',
        record=record,
        parsed=analysis["parsed"],
        score=analysis["score"],
        ats=analysis["ats"],
        feedback=analysis["feedback"],
        custom_jd_used=analysis.get("custom_jd_used", False)
    )

@app.route('/history')
def history():
    """Displays history of all analyzed resumes with search and filter."""
    records = get_all_evaluations()
    return render_template('history.html', records=records)

@app.route('/report/<int:eval_id>')
def report_view(eval_id: int):
    """Clean, printable evaluation report for candidate or recruiter sharing."""
    record = get_evaluation(eval_id)
    if not record:
        flash('Evaluation record not found.', 'warning')
        return redirect(url_for('index'))
        
    analysis = record["analysis_data"]
    return render_template(
        'report_view.html',
        record=record,
        parsed=analysis["parsed"],
        score=analysis["score"],
        ats=analysis["ats"],
        feedback=analysis["feedback"]
    )

@app.route('/delete/<int:eval_id>', methods=['POST'])
def delete_record(eval_id: int):
    """Deletes an evaluation record."""
    delete_evaluation(eval_id)
    flash('Evaluation record deleted successfully.', 'info')
    return redirect(url_for('history'))

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """REST API endpoint for programmatic resume evaluation."""
    if 'resume_file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
        
    file = request.files['resume_file']
    target_role = request.form.get('target_role', 'software_engineer')
    custom_jd = request.form.get('custom_jd', '')
    
    if not allowed_file(file.filename):
        return jsonify({"error": "Only PDF and DOCX files are allowed"}), 400
        
    orig_filename = secure_filename(file.filename)
    unique_prefix = os.urandom(4).hex()
    saved_filename = f"api_{unique_prefix}_{orig_filename}"
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], saved_filename)
    file.save(file_path)
    
    try:
        parsed_data = parse_resume(file_path)
        ats_data = calculate_ats_match(parsed_data["raw_text"], target_role, custom_jd)
        score_data = calculate_resume_score(parsed_data, matched_skills_count=len(ats_data["all_matched_skills"]))
        feedback_items = generate_feedback(parsed_data, score_data, ats_data)
        
        return jsonify({
            "status": "success",
            "candidate_name": parsed_data["contact_info"].get("name"),
            "resume_score": score_data["total_score"],
            "ats_compatibility_score": ats_data["ats_score"],
            "grade": score_data["grade"],
            "rating": score_data["rating"],
            "sub_scores": score_data["sub_scores"],
            "matched_skills": ats_data["all_matched_skills"],
            "missing_skills": ats_data["all_missing_skills"],
            "feedback": feedback_items
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    import webbrowser
    import threading

    port = int(os.environ.get('PORT', 5000))

    def open_browser():
        webbrowser.open_new(f"http://127.0.0.1:{port}")

    # Only open browser once on initial launch, avoiding duplicate tabs on auto-reload
    if not os.environ.get('WERKZEUG_RUN_MAIN'):
        threading.Timer(1.2, open_browser).start()

    app.run(host='0.0.0.0', port=port, debug=True)

