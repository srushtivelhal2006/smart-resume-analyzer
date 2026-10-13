"""
SQLite Database module for Smart Resume Analyzer.
Stores resume metadata, analysis scores, and full evaluation payloads.
"""

import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from config import Config

def get_db_connection():
    """Establishes and returns a connection to the SQLite database."""
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database schema if tables do not exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS evaluations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            candidate_name TEXT,
            candidate_email TEXT,
            candidate_phone TEXT,
            target_role TEXT NOT NULL,
            role_title TEXT NOT NULL,
            resume_score INTEGER NOT NULL,
            ats_score REAL NOT NULL,
            grade TEXT NOT NULL,
            rating TEXT NOT NULL,
            word_count INTEGER DEFAULT 0,
            analysis_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def save_evaluation(
    filename: str,
    candidate_name: str,
    candidate_email: str,
    candidate_phone: str,
    target_role: str,
    role_title: str,
    resume_score: int,
    ats_score: float,
    grade: str,
    rating: str,
    word_count: int,
    analysis_data: Dict[str, Any]
) -> int:
    """Saves a new resume evaluation to the database and returns the record ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO evaluations (
            filename, candidate_name, candidate_email, candidate_phone,
            target_role, role_title, resume_score, ats_score, grade, rating,
            word_count, analysis_json, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        filename,
        candidate_name or "Anonymous Candidate",
        candidate_email or "Not Provided",
        candidate_phone or "Not Provided",
        target_role,
        role_title,
        resume_score,
        ats_score,
        grade,
        rating,
        word_count,
        json.dumps(analysis_data),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))
    record_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return record_id

def get_evaluation(record_id: int) -> Optional[Dict[str, Any]]:
    """Retrieves a single evaluation record by its ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM evaluations WHERE id = ?", (record_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        data = dict(row)
        data["analysis_data"] = json.loads(data["analysis_json"])
        return data
    return None

def get_all_evaluations() -> List[Dict[str, Any]]:
    """Retrieves all evaluations ordered by most recent first."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, filename, candidate_name, candidate_email, target_role, role_title, resume_score, ats_score, grade, rating, word_count, created_at FROM evaluations ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def delete_evaluation(record_id: int) -> bool:
    """Deletes an evaluation record by ID."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM evaluations WHERE id = ?", (record_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted
