import openai
from config import (
    AZURE_OPENAI_API_KEY,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_DEPLOYMENT,
    AZURE_OPENAI_API_VERSION
)

def setup_openai():
    """Configure Azure OpenAI"""
    openai.api_type = "azure"
    openai.api_version = AZURE_OPENAI_API_VERSION
    openai.api_base = AZURE_OPENAI_ENDPOINT
    openai.api_key = AZURE_OPENAI_API_KEY

def generate_study_plan(subject, risk_score, risk_level, attendance, 
                       assignment_marks, quiz_marks, internal_marks):
    """Generate personalized study plan using Azure OpenAI"""
    try:
        setup_openai()
        
        prompt = f"""You are an experienced academic advisor. Create a personalized study plan for a student.
        
Subject: {subject}
Risk Score: {risk_score:.2f}/100
Risk Level: {risk_level}

Current Performance:
- Attendance: {attendance}%
- Assignment Marks: {assignment_marks}/100
- Quiz Marks: {quiz_marks}/100
- Internal Exam Marks: {internal_marks}/100

Provide:
1. Daily study hours recommendation (2-3 sentences)
2. Key topics to focus on (2-3 important areas)
3. Revision schedule (for next 2 weeks)
4. Practice strategy (number of questions and resources)
5. Exam preparation tips (3-4 specific tips)

Keep the response concise, practical, and motivating."""
        
        response = openai.ChatCompletion.create(
            engine=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are a helpful academic advisor providing study guidance."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=800
        )
        
        return response['choices'][0]['message']['content']
    except Exception as e:
        # Fallback recommendation if API fails
        return generate_fallback_recommendation(subject, risk_score, risk_level, 
                                               attendance, assignment_marks, 
                                               quiz_marks, internal_marks)

def generate_fallback_recommendation(subject, risk_score, risk_level, attendance,
                                   assignment_marks, quiz_marks, internal_marks):
    """Generate fallback recommendation without Azure OpenAI"""
    
    study_hours = 3 if risk_score > 60 else (2 if risk_score > 30 else 1.5)
    
    recommendation = f"""
📚 PERSONALIZED STUDY PLAN FOR {subject.upper()}
{'='*50}

🎯 RISK ASSESSMENT:
Risk Score: {risk_score:.2f}/100
Risk Level: {risk_level}

⏰ DAILY STUDY RECOMMENDATION:
Study Hours: {study_hours} hours/day
Best Time: Evening (5-8 PM)
Break Duration: 10 minutes every 45 minutes

📖 KEY FOCUS AREAS:
- Strengthen concepts scoring below 50%
- Complete pending assignments
- Practice advanced problem-solving

📋 REVISION SCHEDULE:
Week 1: Revise Units 1-3 (40 mins/day)
Week 2: Revise Units 4-6 (40 mins/day)
Week 3: Practice tests and solutions (1 hour/day)

📝 PRACTICE STRATEGY:
- Solve 15-20 practice questions daily
- Focus on previous year exam papers
- Attempt mock tests weekly

💡 EXAM PREPARATION TIPS:
1. Start revision 3 weeks before exam
2. Create mind maps for complex topics
3. Form study groups for peer learning
4. Get 7-8 hours of sleep before exam
5. Practice time management during exams

✨ MOTIVATIONAL NOTE:
Your current performance shows potential. With focused effort and consistent practice,
you can improve your scores significantly. Stay positive and dedicated!
    """
    
    return recommendation

def get_weak_subjects_analysis(academic_records):
    """Analyze weak subjects and provide specific improvement suggestions"""
    try:
        setup_openai()
        
        records_text = "\n".join([f"- {r['subject']}: Avg Score {(r['assignment_marks'] + r['quiz_marks'] + r['internal_marks'])/3:.1f}/100" 
                                 for r in academic_records])
        
        prompt = f"""Analyze the following academic records and provide targeted improvement suggestions.
        
Academic Records:
{records_text}

For each weak subject (average < 60%):
1. Identify specific weak areas
2. Suggest targeted study methods
3. Recommend resources

Keep response concise and actionable."""
        
        response = openai.ChatCompletion.create(
            engine=AZURE_OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "You are an academic performance analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=600
        )
        
        return response['choices'][0]['message']['content']
    except Exception as e:
        return f"Analysis service temporarily unavailable. Please focus on subjects with scores below 60%.\n\nWeakest Areas:\n{records_text}"