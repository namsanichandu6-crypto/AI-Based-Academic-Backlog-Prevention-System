import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

from config import APP_TITLE, PAGE_CONFIG, COLORS
from utils.database import (
    initialize_database,
    register_student,
    login_student,
    get_student_data,
    add_academic_record,
    get_academic_records,
    save_prediction,
    get_predictions,
    save_study_plan,
    get_study_plan
)
from models.predictor import BacklogPredictor
from utils.ai_recommendation import generate_study_plan, get_weak_subjects_analysis

# Page configuration
st.set_page_config(**PAGE_CONFIG)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.student_id = None
    st.session_state.student_name = None
    st.session_state.student_email = None

# Initialize database
initialize_database()

# Initialize predictor
predictor = BacklogPredictor()

def logout():
    """Logout function"""
    st.session_state.logged_in = False
    st.session_state.student_id = None
    st.session_state.student_name = None
    st.session_state.student_email = None
    st.success("Logged out successfully!")
    st.rerun()

def login_page():
    """Login and Registration Page"""
    st.markdown("""
        <style>
        .login-container {
            max-width: 500px;
            margin: auto;
            padding: 20px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""<h1 style='text-align: center; color: #2c3e50;'>📚 Backlog Predictor AI</h1>""", unsafe_allow_html=True)
        st.markdown("""<p style='text-align: center; color: #7f8c8d; font-size: 16px;'>AI-Based Academic Backlog Prevention System</p>""", unsafe_allow_html=True)
        st.markdown("---")
        
        auth_mode = st.radio("Select Mode:", ["Login", "Register"], horizontal=True)
        
        if auth_mode == "Login":
            st.subheader("🔐 Student Login")
            email = st.text_input("Email:", placeholder="Enter your email")
            password = st.text_input("Password:", type="password", placeholder="Enter your password")
            
            if st.button("Login", use_container_width=True, type="primary"):
                if email and password:
                    success, student = login_student(email, password)
                    if success:
                        st.session_state.logged_in = True
                        st.session_state.student_id = student['id']
                        st.session_state.student_name = student['name']
                        st.session_state.student_email = student['email']
                        st.success(f"Welcome back, {student['name']}!")
                        st.rerun()
                    else:
                        st.error("❌ Invalid email or password!")
                else:
                    st.warning("⚠️ Please fill in all fields!")
        
        else:  # Register
            st.subheader("📝 Student Registration")
            
            name = st.text_input("Full Name:", placeholder="Enter your full name")
            roll_no = st.text_input("Roll Number:", placeholder="Enter your roll number")
            email = st.text_input("Email:", placeholder="Enter your email")
            password = st.text_input("Password:", type="password", placeholder="Create a password")
            confirm_password = st.text_input("Confirm Password:", type="password", placeholder="Confirm your password")
            
            col1, col2 = st.columns(2)
            with col1:
                branch = st.selectbox("Branch:", ["CSE", "ECE", "ME", "CE", "EE", "Other"])
            with col2:
                semester = st.number_input("Semester:", min_value=1, max_value=8, value=1)
            
            if st.button("Register", use_container_width=True, type="primary"):
                if not all([name, roll_no, email, password, confirm_password]):
                    st.warning("⚠️ Please fill in all fields!")
                elif password != confirm_password:
                    st.error("❌ Passwords do not match!")
                elif len(password) < 6:
                    st.warning("⚠️ Password must be at least 6 characters long!")
                else:
                    success, message = register_student(name, roll_no, email, password, branch, semester)
                    if success:
                        st.success(f"✅ {message} You can now login!")
                    else:
                        st.error(f"❌ {message}")

def dashboard():
    """Main Dashboard"""
    # Sidebar
    with st.sidebar:
        st.markdown(f"""<h3 style='color: #2c3e50;'>👤 {st.session_state.student_name}</h3>""", unsafe_allow_html=True)
        st.markdown(f"""<p style='color: #7f8c8d;'>{st.session_state.student_email}</p>""", unsafe_allow_html=True)
        st.markdown("---")
        
        page = st.radio(
            "Navigation:",
            ["Dashboard", "Add Records", "Predictions", "Study Plans", "Analytics", "Recommendations", "Logout"],
            label_visibility="collapsed"
        )
    
    if page == "Logout":
        logout()
    
    elif page == "Dashboard":
        dashboard_page()
    
    elif page == "Add Records":
        add_records_page()
    
    elif page == "Predictions":
        predictions_page()
    
    elif page == "Study Plans":
        study_plans_page()
    
    elif page == "Analytics":
        analytics_page()
    
    elif page == "Recommendations":
        recommendations_page()

def dashboard_page():
    """Dashboard Overview"""
    st.markdown(f"""<h1 style='color: #2c3e50;'>📊 Dashboard Overview</h1>""", unsafe_allow_html=True)
    
    records = get_academic_records(st.session_state.student_id)
    predictions = get_predictions(st.session_state.student_id)
    
    if not records:
        st.info("📌 No academic records found. Please add your records to get started!")
        return
    
    # Summary Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_attendance = np.mean([r['attendance'] for r in records])
        st.metric("Avg Attendance", f"{avg_attendance:.1f}%")
    
    with col2:
        avg_assignment = np.mean([r['assignment_marks'] for r in records])
        st.metric("Avg Assignment", f"{avg_assignment:.1f}/100")
    
    with col3:
        avg_quiz = np.mean([r['quiz_marks'] for r in records])
        st.metric("Avg Quiz", f"{avg_quiz:.1f}/100")
    
    with col4:
        avg_internal = np.mean([r['internal_marks'] for r in records])
        st.metric("Avg Internal", f"{avg_internal:.1f}/100")
    
    st.markdown("---")
    
    # Risk Summary Table
    st.subheader("📋 Subject Risk Summary")
    
    if predictions:
        risk_df = pd.DataFrame(predictions)
        risk_df = risk_df[['subject', 'risk_score', 'risk_level']]
        risk_df['Status'] = risk_df['risk_level'].apply(lambda x: 
            "🟢 Safe" if x == "Low Risk" else 
            ("🟡 Warning" if x == "Medium Risk" else "🔴 Critical")
        )
        
        st.dataframe(risk_df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Quick Stats
    analysis = predictor.analyze_performance(records)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""<div style='background: #2ecc71; padding: 15px; border-radius: 8px;'>
            <h4 style='color: white; margin: 0;'>Low Risk</h4>
            <p style='color: white; font-size: 24px; margin: 10px 0 0 0;'>{analysis['low_risk_count']}</p>
        </div>""", unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""<div style='background: #f39c12; padding: 15px; border-radius: 8px;'>
            <h4 style='color: white; margin: 0;'>Medium Risk</h4>
            <p style='color: white; font-size: 24px; margin: 10px 0 0 0;'>{analysis['medium_risk_count']}</p>
        </div>""", unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""<div style='background: #e74c3c; padding: 15px; border-radius: 8px;'>
            <h4 style='color: white; margin: 0;'>High Risk</h4>
            <p style='color: white; font-size: 24px; margin: 10px 0 0 0;'>{analysis['high_risk_count']}</p>
        </div>""", unsafe_allow_html=True)

def add_records_page():
    """Add Academic Records Page"""
    st.markdown(f"""<h1 style='color: #2c3e50;'>📝 Add Academic Records</h1>""", unsafe_allow_html=True)
    
    st.info("Enter your academic performance for each subject to predict backlog risk.")
    
    with st.form("academic_record_form"):
        subject = st.text_input("Subject Name:", placeholder="e.g., Data Structures")
        
        col1, col2 = st.columns(2)
        with col1:
            attendance = st.slider("Attendance (%):", 0.0, 100.0, 75.0)
            assignment_marks = st.slider("Assignment Marks (%):", 0.0, 100.0, 70.0)
        
        with col2:
            quiz_marks = st.slider("Quiz Marks (%):", 0.0, 100.0, 65.0)
            internal_marks = st.slider("Internal Exam Marks (%):", 0.0, 100.0, 60.0)
        
        submitted = st.form_submit_button("Save Record", use_container_width=True, type="primary")
        
        if submitted:
            if not subject:
                st.error("❌ Please enter subject name!")
            else:
                success, message = add_academic_record(
                    st.session_state.student_id,
                    subject,
                    attendance,
                    assignment_marks,
                    quiz_marks,
                    internal_marks
                )
                
                if success:
                    # Calculate prediction
                    prediction = predictor.predict_backlog(
                        attendance, assignment_marks, quiz_marks, internal_marks
                    )
                    
                    # Save prediction
                    save_prediction(
                        st.session_state.student_id,
                        subject,
                        prediction['risk_score'],
                        prediction['risk_level']
                    )
                    
                    st.success(f"✅ Record saved! Risk Level: {prediction['risk_level']}")
                    
                    # Show prediction
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Risk Score", f"{prediction['risk_score']:.2f}/100")
                    with col2:
                        st.metric("Risk Level", prediction['risk_level'])
                    with col3:
                        st.metric("Status", prediction['emoji'])
                else:
                    st.error(f"❌ {message}")
    
    st.markdown("---")
    st.subheader("📚 Your Current Records")
    
    records = get_academic_records(st.session_state.student_id)
    if records:
        df = pd.DataFrame(records)
        st.dataframe(df[['subject', 'attendance', 'assignment_marks', 'quiz_marks', 'internal_marks']], 
                    use_container_width=True, hide_index=True)
    else:
        st.info("No records added yet.")

def predictions_page():
    """Predictions Page"""
    st.markdown(f"""<h1 style='color: #2c3e50;'>🎯 Backlog Risk Predictions</h1>""", unsafe_allow_html=True)
    
    predictions = get_predictions(st.session_state.student_id)
    
    if not predictions:
        st.info("📌 No predictions available. Please add academic records first!")
        return
    
    # Risk Distribution
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📊 Risk Assessment by Subject")
        
        pred_df = pd.DataFrame(predictions)
        pred_df = pred_df.sort_values('risk_score', ascending=False)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        colors_list = [COLORS['high_risk'] if score > 60 else 
                      (COLORS['medium_risk'] if score > 30 else COLORS['low_risk']) 
                      for score in pred_df['risk_score']]
        
        bars = ax.barh(pred_df['subject'], pred_df['risk_score'], color=colors_list)
        ax.axvline(30, color='yellow', linestyle='--', alpha=0.5, label='Medium Risk Threshold')
        ax.axvline(60, color='red', linestyle='--', alpha=0.5, label='High Risk Threshold')
        ax.set_xlabel('Risk Score', fontsize=12)
        ax.set_title('Backlog Risk Score by Subject', fontsize=14, fontweight='bold')
        ax.legend()
        plt.tight_layout()
        st.pyplot(fig)
    
    with col2:
        st.subheader("📈 Risk Distribution")
        
        risk_counts = pred_df['risk_level'].value_counts()
        
        fig, ax = plt.subplots(figsize=(8, 6))
        colors_pie = [COLORS['low_risk'], COLORS['medium_risk'], COLORS['high_risk']]
        
        ax.pie(risk_counts.values, 
              labels=risk_counts.index, 
              colors=colors_pie[:len(risk_counts)],
              autopct='%1.1f%%',
              startangle=90)
        ax.set_title('Risk Distribution', fontsize=14, fontweight='bold')
        st.pyplot(fig)
    
    st.markdown("---")
    st.subheader("📋 Detailed Risk Analysis")
    
    for idx, pred in enumerate(predictions, 1):
        status = "🟢" if pred['risk_level'] == "Low Risk" else \
                 ("🟡" if pred['risk_level'] == "Medium Risk" else "🔴")
        
        with st.expander(f"{status} {pred['subject']} - {pred['risk_level']}"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Risk Score", f"{pred['risk_score']:.2f}")
            with col2:
                st.metric("Risk Level", pred['risk_level'])
            with col3:
                percentage = (pred['risk_score'] / 100) * 100
                st.metric("Risk %", f"{percentage:.1f}%")

def study_plans_page():
    """Study Plans Page"""
    st.markdown(f"""<h1 style='color: #2c3e50;'>📚 Personalized Study Plans</h1>""", unsafe_allow_html=True)
    
    records = get_academic_records(st.session_state.student_id)
    predictions = get_predictions(st.session_state.student_id)
    
    if not records or not predictions:
        st.info("📌 Please add academic records first to generate study plans.")
        return
    
    # Filter high-risk subjects
    high_risk_subjects = [p['subject'] for p in predictions if p['risk_level'] in ["Medium Risk", "High Risk"]]
    
    if not high_risk_subjects:
        st.success("✅ Great! You don't have any subjects at risk. Keep up the good work!")
        return
    
    selected_subject = st.selectbox("Select Subject:", high_risk_subjects)
    
    if st.button("Generate Study Plan", type="primary", use_container_width=True):
        with st.spinner("🤖 Generating personalized study plan..."):
            # Get subject details
            subject_record = next((r for r in records if r['subject'] == selected_subject), None)
            subject_prediction = next((p for p in predictions if p['subject'] == selected_subject), None)
            
            if subject_record and subject_prediction:
                study_plan = generate_study_plan(
                    selected_subject,
                    subject_prediction['risk_score'],
                    subject_prediction['risk_level'],
                    subject_record['attendance'],
                    subject_record['assignment_marks'],
                    subject_record['quiz_marks'],
                    subject_record['internal_marks']
                )
                
                # Save study plan
                save_study_plan(st.session_state.student_id, selected_subject, study_plan)
                
                st.markdown(study_plan)
                
                # Download button
                st.download_button(
                    label="📥 Download Study Plan",
                    data=study_plan,
                    file_name=f"study_plan_{selected_subject}_{datetime.now().strftime('%Y%m%d')}.txt",
                    mime="text/plain"
                )

def analytics_page():
    """Analytics Page"""
    st.markdown(f"""<h1 style='color: #2c3e50;'>📈 Performance Analytics</h1>""", unsafe_allow_html=True)
    
    records = get_academic_records(st.session_state.student_id)
    
    if not records:
        st.info("📌 No data available. Please add academic records first!")
        return
    
    df = pd.DataFrame(records)
    
    # Attendance Analysis
    st.subheader("📍 Attendance Analysis")
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(df['subject'], df['attendance'], color=COLORS['low_risk'])
    ax.axhline(75, color='orange', linestyle='--', alpha=0.7, label='Minimum Threshold (75%)')
    ax.set_ylabel('Attendance (%)', fontsize=12)
    ax.set_title('Attendance by Subject', fontsize=14, fontweight='bold')
    ax.legend()
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    st.pyplot(fig)
    
    st.markdown("---")
    
    # Marks Comparison
    st.subheader("📊 Marks Comparison")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig, ax = plt.subplots(figsize=(10, 5))
        x = np.arange(len(df))
        width = 0.2
        
        ax.bar(x - width*1.5, df['assignment_marks'], width, label='Assignment', color='#3498db')
        ax.bar(x - width/2, df['quiz_marks'], width, label='Quiz', color='#2ecc71')
        ax.bar(x + width/2, df['internal_marks'], width, label='Internal', color='#e74c3c')
        
        ax.set_ylabel('Marks (%)', fontsize=12)
        ax.set_title('Subject-wise Marks Distribution', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(df['subject'], rotation=45, ha='right')
        ax.legend()
        plt.tight_layout()
        st.pyplot(fig)
    
    with col2:
        fig, ax = plt.subplots(figsize=(10, 5))
        
        avg_assignment = df['assignment_marks'].mean()
        avg_quiz = df['quiz_marks'].mean()
        avg_internal = df['internal_marks'].mean()
        
        categories = ['Assignment', 'Quiz', 'Internal']
        values = [avg_assignment, avg_quiz, avg_internal]
        
        ax.plot(categories, values, marker='o', linewidth=2, markersize=8)
        ax.fill_between(range(len(categories)), values, alpha=0.3)
        ax.set_ylabel('Average Marks (%)', fontsize=12)
        ax.set_title('Average Performance Trend', fontsize=14, fontweight='bold')
        ax.set_ylim(0, 100)
        plt.grid(alpha=0.3)
        plt.tight_layout()
        st.pyplot(fig)
    
    st.markdown("---")
    
    # Statistics
    st.subheader("📊 Statistical Summary")
    
    stats_data = {
        'Metric': ['Average', 'Maximum', 'Minimum', 'Std Dev'],
        'Attendance': [
            f"{df['attendance'].mean():.2f}%",
            f"{df['attendance'].max():.2f}%",
            f"{df['attendance'].min():.2f}%",
            f"{df['attendance'].std():.2f}%"
        ],
        'Assignment': [
            f"{df['assignment_marks'].mean():.2f}",
            f"{df['assignment_marks'].max():.2f}",
            f"{df['assignment_marks'].min():.2f}",
            f"{df['assignment_marks'].std():.2f}"
        ],
        'Quiz': [
            f"{df['quiz_marks'].mean():.2f}",
            f"{df['quiz_marks'].max():.2f}",
            f"{df['quiz_marks'].min():.2f}",
            f"{df['quiz_marks'].std():.2f}"
        ],
        'Internal': [
            f"{df['internal_marks'].mean():.2f}",
            f"{df['internal_marks'].max():.2f}",
            f"{df['internal_marks'].min():.2f}",
            f"{df['internal_marks'].std():.2f}"
        ]
    }
    
    stats_df = pd.DataFrame(stats_data)
    st.dataframe(stats_df, use_container_width=True, hide_index=True)

def recommendations_page():
    """AI Recommendations Page"""
    st.markdown(f"""<h1 style='color: #2c3e50;'>💡 AI Recommendations</h1>""", unsafe_allow_html=True)
    
    records = get_academic_records(st.session_state.student_id)
    predictions = get_predictions(st.session_state.student_id)
    
    if not records or not predictions:
        st.info("📌 No data available. Please add academic records first!")
        return
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        avg_attendance = np.mean([r['attendance'] for r in records])
        st.metric("Overall Attendance", f"{avg_attendance:.1f}%")
    
    with col2:
        high_risk = sum(1 for p in predictions if p['risk_level'] == "High Risk")
        st.metric("High Risk Subjects", high_risk)
    
    with col3:
        avg_internal = np.mean([r['internal_marks'] for r in records])
        st.metric("Avg Internal Marks", f"{avg_internal:.1f}/100")
    
    st.markdown("---")
    
    # Weak Subjects
    st.subheader("🎯 Weak Subject Identification")
    
    weak_subjects = [p for p in predictions if p['risk_level'] in ["Medium Risk", "High Risk"]]
    weak_subjects = sorted(weak_subjects, key=lambda x: x['risk_score'], reverse=True)
    
    if weak_subjects:
        for subject in weak_subjects[:5]:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"**{subject['subject']}**")
            with col2:
                st.write(f"Risk: {subject['risk_score']:.1f}")
    else:
        st.success("✅ No weak subjects identified!")
    
    st.markdown("---")
    
    # General Recommendations
    st.subheader("💡 Personalized Improvement Suggestions")
    
    if st.button("Get AI Recommendations", type="primary", use_container_width=True):
        with st.spinner("🤖 Analyzing your performance..."):
            recommendations = get_weak_subjects_analysis(records)
            st.markdown(recommendations)
    
    st.markdown("---")
    
    # Study Tips
    st.subheader("📚 General Study Tips")
    
    tips = [
        "🎯 Set specific, measurable goals for each subject",
        "⏰ Follow a consistent study schedule (minimum 2-3 hours daily)",
        "📝 Take regular notes and summarize key concepts",
        "🔄 Review topics frequently to improve retention",
        "👥 Form study groups with peers for better understanding",
        "💤 Get adequate sleep (7-8 hours) for better memory",
        "🧘 Practice mindfulness and stress management techniques",
        "✍️ Solve previous year question papers",
        "🗣️ Clarify doubts with instructors promptly",
        "📱 Minimize distractions during study sessions"
    ]
    
    for tip in tips:
        st.info(tip)

# Main App
def main():
    if st.session_state.logged_in:
        dashboard()
    else:
        login_page()

if __name__ == "__main__":
    main()