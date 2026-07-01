# 📚 Complete Step-by-Step Development Guide
## AI-Based Academic Backlog Prevention System

---

## 🎯 Project Overview

This guide provides a **detailed walkthrough** for building the entire AI application from scratch, perfect for beginners and internship projects.

### What You'll Learn:
- Setting up the development environment
- Building machine learning models
- Creating database schemas
- Integrating Azure AI services
- Building interactive UI with Streamlit
- Deploying to production

---

## 📋 Table of Contents

1. [Environment Setup](#environment-setup)
2. [Project Architecture](#project-architecture)
3. [Database Design](#database-design)
4. [ML Model Development](#ml-model-development)
5. [Backend Development](#backend-development)
6. [Frontend Development](#frontend-development)
7. [AI Integration](#ai-integration)
8. [Testing & Debugging](#testing--debugging)
9. [Deployment](#deployment)

---

# 1️⃣ ENVIRONMENT SETUP

## Step 1.1: Install Python

### Windows
```bash
# Download from https://www.python.org/downloads/
# Or use winget
winget install Python.Python.3.9

# Verify installation
python --version
pip --version
```

### macOS
```bash
brew install python@3.9
python3 --version
pip3 --version
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.9 python3-pip python3-venv
python3 --version
pip3 --version
```

---

## Step 1.2: Create Project Directory

```bash
# Create project folder
mkdir AI-Based-Academic-Backlog-Prevention-System
cd AI-Based-Academic-Backlog-Prevention-System

# Create subdirectories
mkdir models utils data reports static screenshots tests
touch app.py config.py requirements.txt .env .gitignore
```

**Directory Structure:**
```
AI-Based-Academic-Backlog-Prevention-System/
├── app.py                 # Main application
├── config.py             # Configuration
├── requirements.txt      # Dependencies
├── .env                  # Environment variables
├── .gitignore           # Git ignore
├── models/
│   ├── __init__.py
│   └── predictor.py     # ML model
├── utils/
│   ├── __init__.py
│   ├── database.py      # Database
│   └── ai_recommendation.py  # Azure integration
├── data/
│   └── sample_data.csv  # Test data
├── tests/
│   ├── test_database.py
│   ├── test_predictor.py
│   ├── test_ai.py
│   └── test_integration.py
└── README.md           # Documentation
```

---

## Step 1.3: Create Virtual Environment

### Windows
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Verify activation (you should see (venv) in terminal)
```

### macOS/Linux
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Verify activation (you should see (venv) in terminal)
```

---

## Step 1.4: Install Required Packages

Create `requirements.txt`:

```txt
streamlit==1.28.1
pandas==2.0.3
numpy==1.24.3
scikit-learn==1.3.0
matplotlib==3.7.2
seaborn==0.12.2
python-dotenv==1.0.0
openai==0.27.8
requests==2.31.0
pillow==10.0.0
plotly==5.16.1
pytest==7.4.0
pytest-cov==4.1.0
```

Install packages:
```bash
pip install -r requirements.txt
```

**Verify Installation:**
```bash
python
>>> import streamlit
>>> import pandas
>>> import sklearn
>>> import openai
>>> print("All packages installed successfully!")
>>> exit()
```

---

## Step 1.5: Setup Git Repository

```bash
# Initialize git
git init

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/AI-Based-Academic-Backlog-Prevention-System.git

# Create .gitignore
echo "venv/" > .gitignore
echo ".env" >> .gitignore
echo "__pycache__/" >> .gitignore
echo "*.db" >> .gitignore
echo ".pytest_cache/" >> .gitignore

# Initial commit
git add .
git commit -m "Initial project setup"
git push -u origin main
```

---

# 2️⃣ PROJECT ARCHITECTURE

## Step 2.1: Understand the Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    STREAMLIT FRONTEND                        │
│  (UI Pages: Login, Dashboard, Records, Predictions, etc.)   │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                   APPLICATION LAYER                          │
│  (app.py - Page Logic, Navigation, State Management)        │
└──────────────────────┬──────────────────────────────────────┘
                       │
     ┌─────────────────┼─────────────────┐
     │                 │                 │
┌────▼────┐    ┌──────▼──────┐  ┌──────▼──────┐
│  Models  │    │   Database  │  │   AI Engine │
│(ML Logic)│    │  (SQLite)   │  │   (Azure)   │
└─────────┘    └─────────────┘  └─────────────┘
```

---

## Step 2.2: Create Configuration File

**`config.py`** - Central configuration management:

```python
import os
from dotenv import load_dotenv

load_dotenv()

# ============ AZURE OPENAI CONFIGURATION ============
AZURE_OPENAI_API_KEY = os.getenv('AZURE_OPENAI_API_KEY')
AZURE_OPENAI_ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')
AZURE_OPENAI_DEPLOYMENT = os.getenv('AZURE_OPENAI_DEPLOYMENT')
AZURE_OPENAI_API_VERSION = os.getenv('AZURE_OPENAI_API_VERSION', '2023-05-15')

# ============ DATABASE CONFIGURATION ============
DATABASE_PATH = os.getenv('DATABASE_PATH', './database.db')

# ============ RISK LEVEL THRESHOLDS ============
# Risk Score: 0-30 (Low), 31-60 (Medium), 61-100 (High)
RISK_LOW_THRESHOLD = 30
RISK_MEDIUM_THRESHOLD = 60
RISK_HIGH_THRESHOLD = 100

# ============ RISK SCORE WEIGHTS ============
# Formula: risk = (100-attend)*0.25 + (100-assign)*0.20 + 
#                 (100-quiz)*0.20 + (100-internal)*0.35
ATTENDANCE_WEIGHT = 0.25
ASSIGNMENT_WEIGHT = 0.20
QUIZ_WEIGHT = 0.20
INTERNAL_WEIGHT = 0.35

# ============ STREAMLIT CONFIGURATION ============
APP_TITLE = "AI-Based Academic Backlog Prevention System"
PAGE_CONFIG = {
    "page_title": "Backlog Predictor AI",
    "page_icon": "📚",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# ============ UI COLORS ============
COLORS = {
    "low_risk": "#2ecc71",      # Green
    "medium_risk": "#f39c12",   # Orange
    "high_risk": "#e74c3c"      # Red
}

print("✅ Configuration loaded successfully!")
```

**Create `.env` file:**

```env
# Azure OpenAI
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your_deployment_name
AZURE_OPENAI_API_VERSION=2023-05-15

# Database
DATABASE_PATH=./database.db
```

---

# 3️⃣ DATABASE DESIGN

## Step 3.1: Understand Database Schema

### ER Diagram:
```
┌──────────────────┐
│    STUDENTS      │
├──────────────────┤
│ id (PK)          │
│ name             │
│ roll_no (UNIQUE) │
│ email (UNIQUE)   │
│ password         │
│ branch           │
│ semester         │
└─────────┬────────┘
          │ 1:M
          │
┌─────────▼──────────────────┐
│  ACADEMIC_RECORDS          │
├────────────────────────────┤
│ id (PK)                    │
│ student_id (FK)            │
│ subject                    │
│ attendance                 │
│ assignment_marks           │
│ quiz_marks                 │
│ internal_marks             │
│ created_at                 │
└────────────────────────────┘

┌──────────────────┐
│   PREDICTIONS    │
├──────────────────┤
│ id (PK)          │
│ student_id (FK)  │
│ subject          │
│ risk_score       │
│ risk_level       │
│ created_at       │
└──────────────────┘

┌──────────────────┐
│  STUDY_PLANS     │
├──────────────────┤
│ id (PK)          │
│ student_id (FK)  │
│ subject          │
│ study_plan (TEXT)│
│ created_at       │
└──────────────────┘
```

---

# 4️⃣ ML MODEL DEVELOPMENT

## Step 4.1: Understand Risk Prediction

**Risk Score Formula:**
```
Risk Score = (100 - Attendance) × 0.25 +
             (100 - Assignment Marks) × 0.20 +
             (100 - Quiz Marks) × 0.20 +
             (100 - Internal Marks) × 0.35

Range: 0-100
- 0-30: Low Risk 🟢
- 31-60: Medium Risk 🟡
- 61-100: High Risk 🔴
```

**Why these weights?**
- Internal Exam (0.35): Most important, final assessment
- Attendance (0.25): Predicts engagement and understanding
- Assignment (0.20): Shows practical skills
- Quiz (0.20): Tests concept understanding

---

# 5️⃣ BACKEND DEVELOPMENT

## Step 5.1: Database Module

**`utils/database.py`**:

```python
import sqlite3
import hashlib
from config import DATABASE_PATH

def get_connection():
    """Create and return database connection"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def initialize_database():
    """Create all database tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create STUDENTS table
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
    
    # Create ACADEMIC_RECORDS table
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
    
    # Create PREDICTIONS table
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
    
    # Create STUDY_PLANS table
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
    print("✅ Database initialized successfully!")

# ============ AUTHENTICATION FUNCTIONS ============

def register_student(name, roll_no, email, password, branch, semester):
    """Register a new student"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        hashed_password = hash_password(password)
        
        cursor.execute('''
            INSERT INTO students 
            (name, roll_no, email, password, branch, semester)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, roll_no, email, hashed_password, branch, semester))
        
        conn.commit()
        conn.close()
        return True, "Registration successful!"
    except sqlite3.IntegrityError as e:
        return False, f"Error: Email or Roll Number already exists"

def login_student(email, password):
    """Authenticate student login"""
    conn = get_connection()
    cursor = conn.cursor()
    hashed_password = hash_password(password)
    
    cursor.execute('''
        SELECT id, name, email, branch, semester 
        FROM students
        WHERE email = ? AND password = ?
    ''', (email, hashed_password))
    
    student = cursor.fetchone()
    conn.close()
    
    if student:
        return True, dict(student)
    return False, None

# ============ ACADEMIC RECORD FUNCTIONS ============

def add_academic_record(student_id, subject, attendance, 
                       assignment_marks, quiz_marks, internal_marks):
    """Add or update academic record"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Delete existing record
        cursor.execute('''
            DELETE FROM academic_records 
            WHERE student_id = ? AND subject = ?
        ''', (student_id, subject))
        
        # Insert new record
        cursor.execute('''
            INSERT INTO academic_records 
            (student_id, subject, attendance, assignment_marks, 
             quiz_marks, internal_marks)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (student_id, subject, attendance, assignment_marks, 
              quiz_marks, internal_marks))
        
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
        SELECT * FROM academic_records 
        WHERE student_id = ?
        ORDER BY subject
    ''', (student_id,))
    
    records = cursor.fetchall()
    conn.close()
    
    return [dict(record) for record in records]

# ============ PREDICTION FUNCTIONS ============

def save_prediction(student_id, subject, risk_score, risk_level):
    """Save risk prediction"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            DELETE FROM predictions 
            WHERE student_id = ? AND subject = ?
        ''', (student_id, subject))
        
        cursor.execute('''
            INSERT INTO predictions 
            (student_id, subject, risk_score, risk_level)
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
        SELECT * FROM predictions 
        WHERE student_id = ?
        ORDER BY risk_score DESC
    ''', (student_id,))
    
    predictions = cursor.fetchall()
    conn.close()
    
    return [dict(prediction) for prediction in predictions]

# ============ STUDY PLAN FUNCTIONS ============

def save_study_plan(student_id, subject, study_plan):
    """Save AI-generated study plan"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            DELETE FROM study_plans 
            WHERE student_id = ? AND subject = ?
        ''', (student_id, subject))
        
        cursor.execute('''
            INSERT INTO study_plans 
            (student_id, subject, study_plan)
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

print("✅ Database module loaded successfully!")
```

---

# 6️⃣ COMPLETE APPLICATION

---

## Created Files Summary

All files have been successfully created! Here's the complete checklist:

### ✅ Core Application Files
1. **app.py** - Complete Streamlit application with all pages
2. **config.py** - Configuration settings
3. **requirements.txt** - Python dependencies
4. **.env.example** - Environment template

### ✅ Backend Modules
5. **utils/database.py** - Database operations
6. **utils/ai_recommendation.py** - Azure OpenAI integration
7. **models/predictor.py** - Machine learning model

### ✅ Package Initializers
8. **utils/__init__.py** - Utils package
9. **models/__init__.py** - Models package

### ✅ Data & Configuration
10. **data/sample_data.csv** - Sample dataset
11. **.gitignore** - Git ignore rules

### ✅ Documentation
12. **README.md** - Complete documentation
13. **DEPLOYMENT.md** - Deployment guide

---

**All 13+ files are ready in your repository!** 🎉