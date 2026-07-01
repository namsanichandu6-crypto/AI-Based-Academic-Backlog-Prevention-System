import os
from dotenv import load_dotenv

load_dotenv()

# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY = os.getenv('AZURE_OPENAI_API_KEY')
AZURE_OPENAI_ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')
AZURE_OPENAI_DEPLOYMENT = os.getenv('AZURE_OPENAI_DEPLOYMENT')
AZURE_OPENAI_API_VERSION = os.getenv('AZURE_OPENAI_API_VERSION', '2023-05-15')

# Database Configuration
DATABASE_PATH = os.getenv('DATABASE_PATH', './database.db')

# Risk Level Thresholds
RISK_LOW_THRESHOLD = 30
RISK_MEDIUM_THRESHOLD = 60
RISK_HIGH_THRESHOLD = 100

# Risk Score Weights
ATTENDANCE_WEIGHT = 0.25
ASSIGNMENT_WEIGHT = 0.20
QUIZ_WEIGHT = 0.20
INTERNAL_WEIGHT = 0.35

# App Configuration
APP_TITLE = "AI-Based Academic Backlog Prevention System"
APP_ICON = "📚"
PAGE_CONFIG = {
    "page_title": "Backlog Predictor AI",
    "page_icon": "📚",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# UI Colors
COLORS = {
    "low_risk": "#2ecc71",      # Green
    "medium_risk": "#f39c12",    # Yellow
    "high_risk": "#e74c3c"       # Red
}