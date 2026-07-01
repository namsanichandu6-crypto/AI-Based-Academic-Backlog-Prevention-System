# 🎓 AI-Based Academic Backlog Prevention System

## Project Overview

**Backlog Predictor AI** is an intelligent web application that predicts the possibility of students getting backlogs (failing subjects) before semester exams and provides personalized study recommendations using AI.

### Key Features
- 🔐 **Student Authentication**: Secure login and registration system
- 📊 **Academic Data Management**: Track attendance, assignments, quizzes, and internal exams
- 🤖 **AI-Powered Risk Prediction**: Calculate backlog risk scores using machine learning
- 📈 **Performance Analytics**: Visualize academic performance with interactive charts
- 💡 **Personalized Study Plans**: AI-generated recommendations using Azure OpenAI
- 🎯 **Risk Classification**: Categorize subjects into Low, Medium, and High risk
- 📚 **Comprehensive Dashboard**: Overview of all academic metrics

## Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.9+
- **Database**: SQLite
- **AI/ML**: 
  - Scikit-learn (Machine Learning)
  - Microsoft Azure OpenAI (Recommendations)
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn, Plotly

## Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git
- Azure OpenAI API credentials

### Step 1: Clone the Repository

```bash
git clone https://github.com/namsanichandu6-crypto/AI-Based-Academic-Backlog-Prevention-System.git
cd AI-Based-Academic-Backlog-Prevention-System
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your Azure OpenAI credentials:

```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your_deployment_name
AZURE_OPENAI_API_VERSION=2023-05-15
DATABASE_PATH=./database.db
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Project Structure

```
AI-Based-Academic-Backlog-Prevention-System/
│
├── app.py                          # Main Streamlit application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── database.db                     # SQLite database (auto-created)
│
├── models/
│   └── predictor.py               # ML model for risk prediction
│
├── utils/
│   ├── database.py                # Database operations
│   └── ai_recommendation.py       # Azure OpenAI integration
│
├── data/
│   └── sample_data.csv            # Sample dataset for testing
│
├── reports/                        # Generated reports directory
├── static/                         # Static assets
├── screenshots/                    # Screenshots for documentation
│
└── README.md                       # This file
```

## Risk Prediction Formula

The system calculates risk scores using a weighted formula:

```
Risk Score = (100 - Attendance) × 0.25 +
             (100 - Assignment Marks) × 0.20 +
             (100 - Quiz Marks) × 0.20 +
             (100 - Internal Marks) × 0.35
```

### Risk Classification
- **🟢 Low Risk** (0-30): Student is performing well
- **🟡 Medium Risk** (31-60): Needs attention and improvement
- **🔴 High Risk** (61-100): Critical - requires immediate intervention

## Database Schema

### Students Table
```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    roll_no TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    branch TEXT NOT NULL,
    semester INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Academic Records Table
```sql
CREATE TABLE academic_records (
    id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    attendance REAL NOT NULL,
    assignment_marks REAL NOT NULL,
    quiz_marks REAL NOT NULL,
    internal_marks REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id)
);
```

### Predictions Table
```sql
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    risk_score REAL NOT NULL,
    risk_level TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id)
);
```

### Study Plans Table
```sql
CREATE TABLE study_plans (
    id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    subject TEXT NOT NULL,
    study_plan TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id)
);
```

## Usage Guide

### 1. Register as a Student
- Click "Register" tab
- Fill in your details (name, roll number, email, branch, semester)
- Create a password and confirm
- Click "Register"

### 2. Add Academic Records
- Navigate to "Add Records" section
- Enter subject details:
  - Attendance percentage
  - Assignment marks
  - Quiz marks
  - Internal exam marks
- The system automatically calculates risk score

### 3. View Predictions
- Go to "Predictions" section
- View risk scores and levels for all subjects
- Analyze risk distribution with charts

### 4. Generate Study Plans
- Navigate to "Study Plans"
- Select a subject at risk
- Click "Generate Study Plan"
- AI will provide personalized recommendations

### 5. Analyze Performance
- Visit "Analytics" section
- View attendance, marks, and performance trends
- Download statistical summaries

### 6. Get AI Recommendations
- Go to "Recommendations"
- Identify weak subjects
- Get AI-powered improvement suggestions
- Follow study tips

## Sample Output

### Dashboard
```
📊 Dashboard Overview

Metrics:
- Avg Attendance: 78.5%
- Avg Assignment: 72.0/100
- Avg Quiz: 68.5/100
- Avg Internal: 65.0/100

Risk Summary:
- Low Risk Subjects: 3
- Medium Risk Subjects: 2
- High Risk Subjects: 1
```

### Risk Prediction Example
```
Subject: DBMS
Attendance: 70%
Assignment Marks: 65/100
Quiz Marks: 60/100
Internal Marks: 55/100

Calculated Risk Score: 72.5
Risk Level: 🔴 High Risk

AI Recommendation:
✓ Increase study time to 2.5 hours daily
✓ Focus on Units 3 and 4
✓ Complete pending assignments
✓ Practice 25 previous year questions
✓ Schedule doubt-clearing session with instructor
```

## API Integration (Azure OpenAI)

The system uses Azure OpenAI API for generating personalized study recommendations:

```python
from utils.ai_recommendation import generate_study_plan

study_plan = generate_study_plan(
    subject="Data Structures",
    risk_score=72.5,
    risk_level="High Risk",
    attendance=70,
    assignment_marks=65,
    quiz_marks=60,
    internal_marks=55
)
```

## Features in Detail

### 🔐 Authentication
- Secure password hashing (SHA256)
- Session management
- Email-based registration

### 📊 Dashboard
- Real-time performance metrics
- Subject-wise risk overview
- Quick statistics

### 🤖 AI Predictions
- Machine learning-based risk calculation
- Multi-factor analysis
- Real-time predictions

### 📈 Analytics
- Attendance trends
- Marks distribution
- Performance comparison
- Statistical analysis

### 💡 Study Plans
- AI-generated recommendations
- Subject-specific strategies
- Daily study schedules
- Revision timelines

### 🎯 Recommendations
- Weak subject identification
- Improvement suggestions
- Exam preparation strategies
- Study tips and best practices

## Deployment Instructions

### Deploy on Streamlit Cloud

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Create Streamlit Cloud Account**
   - Visit [streamlit.io](https://streamlit.io)
   - Sign up with GitHub account

3. **Deploy Application**
   - Click "New app"
   - Select repository and branch
   - Set main file: `app.py`
   - Click "Deploy"

4. **Configure Secrets**
   - Go to App settings
   - Add secrets (`.streamlit/secrets.toml`):
   ```toml
   AZURE_OPENAI_API_KEY = "your_key"
   AZURE_OPENAI_ENDPOINT = "your_endpoint"
   AZURE_OPENAI_DEPLOYMENT = "your_deployment"
   ```

### Deploy on Heroku

1. **Create `Procfile`**
   ```
   web: streamlit run app.py
   ```

2. **Create `runtime.txt`**
   ```
   python-3.9.16
   ```

3. **Deploy**
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   ```

### Deploy on AWS

1. **Create EC2 Instance**
   - Launch Ubuntu instance
   - Install Python and dependencies

2. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd AI-Based-Academic-Backlog-Prevention-System
   ```

3. **Run with Systemd**
   - Create service file
   - Enable and start service

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Azure OpenAI API Error
**Solution**: Verify API credentials in `.env` file
```bash
# Check if .env file exists and has correct values
cat .env
```

### Issue: Database Lock
**Solution**: Delete `database.db` and restart
```bash
rm database.db
streamlit run app.py
```

### Issue: Port Already in Use
**Solution**: Specify different port
```bash
streamlit run app.py --server.port 8502
```

## Sample Data

Load sample data using `data/sample_data.csv`:

```csv
student_name,roll_no,branch,semester,subject,attendance,assignment_marks,quiz_marks,internal_marks
Ahmed Ali,001,CSE,4,Data Structures,70,65,60,55
Ahmed Ali,001,CSE,4,Database Systems,75,70,68,65
Ahmed Ali,001,CSE,4,Web Development,85,80,78,75
```

## Performance Optimization

### Database Indexing
```sql
CREATE INDEX idx_student_id ON academic_records(student_id);
CREATE INDEX idx_predictions ON predictions(student_id);
```

### Caching
```python
@st.cache_data
def get_academic_records(student_id):
    # Database query
    pass
```

## Security Best Practices

✅ **Implemented**
- Password hashing (SHA256)
- Environment variables for secrets
- Session-based authentication
- Input validation

⚠️ **Recommendations**
- Use bcrypt for production
- Implement rate limiting
- Add CSRF protection
- Use HTTPS in production
- Regular security audits

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - Feel free to use this project for educational purposes.

## Support & Contact

- **GitHub**: [namsanichandu6-crypto](https://github.com/namsanichandu6-crypto)
- **Email**: namsanichandu6@gmail.com
- **Issues**: Report bugs on GitHub Issues

## Roadmap

- [ ] Mobile app development
- [ ] Advanced ML models (XGBoost, Neural Networks)
- [ ] Real-time notifications
- [ ] Parent dashboard
- [ ] Instructor analytics
- [ ] Integration with LMS (Canvas, Blackboard)
- [ ] Multi-language support

## Acknowledgments

- Streamlit documentation
- Azure OpenAI platform
- Python data science community
- Contributors and testers

---

**Made with ❤️ for students | Helping prevent academic backlogs with AI**