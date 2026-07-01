# 🚀 Quick Start Guide

## 5-Minute Setup

### Step 1: Clone Repository
```bash
git clone https://github.com/namsanichandu6-crypto/AI-Based-Academic-Backlog-Prevention-System.git
cd AI-Based-Academic-Backlog-Prevention-System
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Setup Environment Variables
```bash
# Copy template
cp .env.example .env

# Edit .env with your Azure OpenAI credentials
# (Optional - app works without it)
```

### Step 5: Run Application
```bash
streamlit run app.py
```

App opens at: http://localhost:8501

---

## Testing

### Run All Tests
```bash
python run_all_tests.py
```

### Run Specific Test Suite
```bash
# Database tests
pytest tests/test_database.py -v

# ML model tests
pytest tests/test_predictor.py -v

# AI module tests
pytest tests/test_ai.py -v

# Integration tests
pytest tests/test_integration.py -v
```

### Manual Test
```bash
python manual_test.py
```

---

## First-Time Usage

### 1. Register as Student
- Click "Register" tab
- Fill in your details:
  - Full Name: Your name
  - Roll Number: Your roll number
  - Email: Your email
  - Password: Create password
  - Branch: Select your branch (CSE, ECE, etc.)
  - Semester: Select semester

### 2. Add Academic Records
- Go to "Add Records" section
- Enter subject name
- Use sliders to set:
  - Attendance (%)
  - Assignment Marks
  - Quiz Marks
  - Internal Exam Marks
- Click "Save Record"

### 3. View Predictions
- Go to "Predictions" section
- See risk assessment for all subjects
- View risk distribution chart

### 4. Check Analytics
- Go to "Analytics" section
- View attendance and marks graphs
- See statistical summary

---

## Sample Data

Load sample data from `data/sample_data.csv` to test:

```bash
student_name,roll_no,email,branch,semester,subject,attendance,assignment_marks,quiz_marks,internal_marks
Ahmed Ali,001,ahmed@college.edu,CSE,4,Data Structures,70,65,60,55
Ahmed Ali,001,ahmed@college.edu,CSE,4,Database Systems,75,70,68,65
```

---

## Key Files

- **app.py** - Main Streamlit application
- **config.py** - Configuration settings
- **models/predictor.py** - ML model
- **utils/database.py** - Database operations
- **utils/ai_recommendation.py** - AI integration
- **tests/** - Test suite

---

## Troubleshooting

### ModuleNotFoundError
```bash
# Reinstall packages
pip install -r requirements.txt
```

### Database Error
```bash
# Remove and recreate database
rm database.db
streamlit run app.py
```

### Port Already in Use
```bash
# Use different port
streamlit run app.py --server.port 8502
```

---

## Documentation

- **README.md** - Complete documentation
- **DEVELOPMENT_GUIDE.md** - Step-by-step development
- **DEPLOYMENT.md** - Deployment instructions
- **QUICK_START.md** - This file

---

## Support

- Check documentation files
- Review test files for examples
- Check GitHub issues

---

**Enjoy using Backlog Predictor AI! 🎓**
