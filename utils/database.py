import sqlite3
import os
from datetime import datetime
from config import DATABASE_PATH
import hashlib

def get_connection():
    """Create database connection"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def initialize_database():
    """Initialize SQLite database with required tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create Students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            branch TEXT NOT NULL,
            semester INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create AcademicRecords table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS academic_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            attendance REAL NOT NULL,
            assignment_marks REAL NOT NULL,
            quiz_marks REAL NOT NULL,
            internal_marks REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    ''')
    
    # Create Predictions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            risk_score REAL NOT NULL,
            risk_level TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    ''')
    
    # Create StudyPlans table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS study_plans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            study_plan TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def register_student(name, roll_no, email, password, branch, semester):
    """Register a new student"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        hashed_password = hash_password(password)
        
        cursor.execute('''
            INSERT INTO students (name, roll_no, email, password, branch, semester)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, roll_no, email, hashed_password, branch, semester))
        
        conn.commit()
        conn.close()
        return True, "Registration successful!"
    except sqlite3.IntegrityError as e:
        return False, f"Error: {str(e)}"

def login_student(email, password):
    """Authenticate student"""
    conn = get_connection()
    cursor = conn.cursor()
    hashed_password = hash_password(password)
    
    cursor.execute('''
        SELECT id, name, email, branch, semester FROM students
        WHERE email = ? AND password = ?
    ''', (email, hashed_password))
    
    student = cursor.fetchone()
    conn.close()
    
    if student:
        return True, dict(student)
    return False, None

def get_student_data(student_id):
    """Get student information"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM students WHERE id = ?
    ''', (student_id,))
    
    student = cursor.fetchone()
    conn.close()
    
    return dict(student) if student else None

def add_academic_record(student_id, subject, attendance, assignment_marks, quiz_marks, internal_marks):
    """Add academic record for a student"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Delete existing record if present
        cursor.execute('''
            DELETE FROM academic_records 
            WHERE student_id = ? AND subject = ?
        ''', (student_id, subject))
        
        # Insert new record
        cursor.execute('''
            INSERT INTO academic_records 
            (student_id, subject, attendance, assignment_marks, quiz_marks, internal_marks)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (student_id, subject, attendance, assignment_marks, quiz_marks, internal_marks))
        
        conn.commit()
        conn.close()
        return True, "Record added successfully!"
    except Exception as e:
        return False, f"Error: {str(e)}"

def get_academic_records(student_id):
    """Get all academic records for a student"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM academic_records WHERE student_id = ?
        ORDER BY subject
    ''', (student_id,))
    
    records = cursor.fetchall()
    conn.close()
    
    return [dict(record) for record in records]

def save_prediction(student_id, subject, risk_score, risk_level):
    """Save risk prediction for a subject"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Delete existing prediction if present
        cursor.execute('''
            DELETE FROM predictions 
            WHERE student_id = ? AND subject = ?
        ''', (student_id, subject))
        
        # Insert new prediction
        cursor.execute('''
            INSERT INTO predictions (student_id, subject, risk_score, risk_level)
            VALUES (?, ?, ?, ?)
        ''', (student_id, subject, risk_score, risk_level))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

def get_predictions(student_id):
    """Get all predictions for a student"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM predictions WHERE student_id = ?
        ORDER BY risk_score DESC
    ''', (student_id,))
    
    predictions = cursor.fetchall()
    conn.close()
    
    return [dict(prediction) for prediction in predictions]

def save_study_plan(student_id, subject, study_plan):
    """Save AI-generated study plan"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Delete existing plan if present
        cursor.execute('''
            DELETE FROM study_plans 
            WHERE student_id = ? AND subject = ?
        ''', (student_id, subject))
        
        # Insert new plan
        cursor.execute('''
            INSERT INTO study_plans (student_id, subject, study_plan)
            VALUES (?, ?, ?)
        ''', (student_id, subject, study_plan))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

def get_study_plan(student_id, subject):
    """Get study plan for a subject"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT study_plan FROM study_plans 
        WHERE student_id = ? AND subject = ?
    ''', (student_id, subject))
    
    result = cursor.fetchone()
    conn.close()
    
    return result['study_plan'] if result else None