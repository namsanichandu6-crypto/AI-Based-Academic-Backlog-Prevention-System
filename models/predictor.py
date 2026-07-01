import numpy as np
from config import (
    RISK_LOW_THRESHOLD,
    RISK_MEDIUM_THRESHOLD,
    RISK_HIGH_THRESHOLD,
    ATTENDANCE_WEIGHT,
    ASSIGNMENT_WEIGHT,
    QUIZ_WEIGHT,
    INTERNAL_WEIGHT
)

class BacklogPredictor:
    """Machine Learning model for predicting backlog risk"""
    
    def __init__(self):
        self.attendance_weight = ATTENDANCE_WEIGHT
        self.assignment_weight = ASSIGNMENT_WEIGHT
        self.quiz_weight = QUIZ_WEIGHT
        self.internal_weight = INTERNAL_WEIGHT
    
    def calculate_risk_score(self, attendance, assignment_marks, quiz_marks, internal_marks):
        """
        Calculate risk score using weighted formula
        
        Risk Score = (100 - attendance)*0.25 + (100 - assignment_marks)*0.20 + 
                     (100 - quiz_marks)*0.20 + (100 - internal_marks)*0.35
        """
        # Normalize scores to 0-100 range
        attendance = max(0, min(100, attendance))
        assignment_marks = max(0, min(100, assignment_marks))
        quiz_marks = max(0, min(100, quiz_marks))
        internal_marks = max(0, min(100, internal_marks))
        
        risk_score = (
            (100 - attendance) * self.attendance_weight +
            (100 - assignment_marks) * self.assignment_weight +
            (100 - quiz_marks) * self.quiz_weight +
            (100 - internal_marks) * self.internal_weight
        )
        
        return round(risk_score, 2)
    
    def classify_risk_level(self, risk_score):
        """
        Classify risk level based on score
        
        0-30: Low Risk
        31-60: Medium Risk
        61-100: High Risk
        """
        if risk_score <= RISK_LOW_THRESHOLD:
            return "Low Risk", "🟢"
        elif risk_score <= RISK_MEDIUM_THRESHOLD:
            return "Medium Risk", "🟡"
        else:
            return "High Risk", "🔴"
    
    def predict_backlog(self, attendance, assignment_marks, quiz_marks, internal_marks):
        """
        Complete prediction: calculate score and classify risk
        """
        risk_score = self.calculate_risk_score(
            attendance, assignment_marks, quiz_marks, internal_marks
        )
        risk_level, emoji = self.classify_risk_level(risk_score)
        
        return {
            'risk_score': risk_score,
            'risk_level': risk_level,
            'emoji': emoji
        }
    
    def get_risk_color(self, risk_level):
        """Get color code for risk level"""
        colors = {
            "Low Risk": "#2ecc71",
            "Medium Risk": "#f39c12",
            "High Risk": "#e74c3c"
        }
        return colors.get(risk_level, "#95a5a6")
    
    def analyze_performance(self, academic_records):
        """
        Analyze overall performance and identify weak areas
        """
        if not academic_records:
            return None
        
        records = np.array(academic_records)
        
        analysis = {
            'total_subjects': len(academic_records),
            'avg_attendance': np.mean([r['attendance'] for r in academic_records]),
            'avg_assignment': np.mean([r['assignment_marks'] for r in academic_records]),
            'avg_quiz': np.mean([r['quiz_marks'] for r in academic_records]),
            'avg_internal': np.mean([r['internal_marks'] for r in academic_records]),
            'high_risk_count': 0,
            'medium_risk_count': 0,
            'low_risk_count': 0
        }
        
        predictions = []
        for record in academic_records:
            pred = self.predict_backlog(
                record['attendance'],
                record['assignment_marks'],
                record['quiz_marks'],
                record['internal_marks']
            )
            predictions.append(pred)
            
            if pred['risk_level'] == "High Risk":
                analysis['high_risk_count'] += 1
            elif pred['risk_level'] == "Medium Risk":
                analysis['medium_risk_count'] += 1
            else:
                analysis['low_risk_count'] += 1
        
        analysis['predictions'] = predictions
        analysis['overall_risk'] = self._calculate_overall_risk(predictions)
        
        return analysis
    
    def _calculate_overall_risk(self, predictions):
        """Calculate overall backlog risk for the student"""
        if not predictions:
            return "Low Risk"
        
        high_risk_percentage = (sum(1 for p in predictions if p['risk_level'] == "High Risk") / len(predictions)) * 100
        
        if high_risk_percentage > 50:
            return "Critical"
        elif high_risk_percentage > 25:
            return "High"
        elif any(p['risk_level'] == "High Risk" for p in predictions):
            return "Medium"
        else:
            return "Low"