"""Unit tests for ML predictor module"""

import pytest
import numpy as np
from models.predictor import BacklogPredictor
from config import (
    RISK_LOW_THRESHOLD,
    RISK_MEDIUM_THRESHOLD,
    ATTENDANCE_WEIGHT,
    ASSIGNMENT_WEIGHT,
    QUIZ_WEIGHT,
    INTERNAL_WEIGHT
)


class TestBacklogPredictor:
    """Test suite for BacklogPredictor class"""
    
    @pytest.fixture
    def predictor(self):
        """Initialize predictor for each test"""
        return BacklogPredictor()
    
    # ============ TEST RISK SCORE CALCULATION ============
    
    def test_risk_score_perfect_scores(self, predictor):
        """Test risk score with perfect marks (100%)"""
        score = predictor.calculate_risk_score(100, 100, 100, 100)
        
        assert score == 0.0, "Perfect scores should have 0 risk"
        print("✅ Perfect scores test passed")
    
    def test_risk_score_zero_scores(self, predictor):
        """Test risk score with all zeros"""
        score = predictor.calculate_risk_score(0, 0, 0, 0)
        
        assert score == 100.0, "Zero scores should have 100% risk"
        print("✅ Zero scores test passed")
    
    def test_risk_score_calculation(self, predictor):
        """Test risk score calculation formula"""
        # Test case: attendance=70, assignment=65, quiz=60, internal=55
        # Expected: (100-70)*0.25 + (100-65)*0.20 + (100-60)*0.20 + (100-55)*0.35
        #         = 30*0.25 + 35*0.20 + 40*0.20 + 45*0.35
        #         = 7.5 + 7.0 + 8.0 + 15.75
        #         = 38.25
        
        score = predictor.calculate_risk_score(70, 65, 60, 55)
        
        assert score == 38.25, f"Expected 38.25, got {score}"
        print(f"✅ Risk score calculation test passed (Score: {score})")
    
    def test_risk_score_normalization(self, predictor):
        """Test that scores are normalized to 0-100 range"""
        # Scores > 100 should be clamped to 100
        score1 = predictor.calculate_risk_score(150, 120, 110, 105)
        assert score1 == 0.0, "Scores > 100 should be normalized"
        
        # Scores < 0 should be clamped to 0
        score2 = predictor.calculate_risk_score(-10, -20, -30, -40)
        assert score2 == 100.0, "Scores < 0 should be normalized"
        
        print("✅ Score normalization test passed")
    
    def test_average_case(self, predictor):
        """Test average performance case"""
        score = predictor.calculate_risk_score(75, 70, 65, 60)
        
        # Expected: (100-75)*0.25 + (100-70)*0.20 + (100-65)*0.20 + (100-60)*0.35
        #         = 25*0.25 + 30*0.20 + 35*0.20 + 40*0.35
        #         = 6.25 + 6.0 + 7.0 + 14.0 = 33.25
        
        assert score == 33.25, f"Expected 33.25, got {score}"
        print(f"✅ Average case test passed (Score: {score})")
    
    # ============ TEST RISK LEVEL CLASSIFICATION ============
    
    def test_classify_low_risk(self, predictor):
        """Test classification of low risk"""
        level, emoji = predictor.classify_risk_level(15)
        
        assert level == "Low Risk", "Score 15 should be low risk"
        assert emoji == "🟢", "Low risk should have green emoji"
        print("✅ Low risk classification test passed")
    
    def test_classify_medium_risk(self, predictor):
        """Test classification of medium risk"""
        level, emoji = predictor.classify_risk_level(45)
        
        assert level == "Medium Risk", "Score 45 should be medium risk"
        assert emoji == "🟡", "Medium risk should have yellow emoji"
        print("✅ Medium risk classification test passed")
    
    def test_classify_high_risk(self, predictor):
        """Test classification of high risk"""
        level, emoji = predictor.classify_risk_level(75)
        
        assert level == "High Risk", "Score 75 should be high risk"
        assert emoji == "🔴", "High risk should have red emoji"
        print("✅ High risk classification test passed")
    
    def test_classify_threshold_values(self, predictor):
        """Test classification at threshold values"""
        # At threshold values
        level1, _ = predictor.classify_risk_level(RISK_LOW_THRESHOLD)
        assert level1 == "Low Risk", "At low threshold should be low risk"
        
        level2, _ = predictor.classify_risk_level(RISK_LOW_THRESHOLD + 1)
        assert level2 == "Medium Risk", "Just above low threshold should be medium risk"
        
        level3, _ = predictor.classify_risk_level(RISK_MEDIUM_THRESHOLD)
        assert level3 == "Medium Risk", "At medium threshold should be medium risk"
        
        level4, _ = predictor.classify_risk_level(RISK_MEDIUM_THRESHOLD + 1)
        assert level4 == "High Risk", "Just above medium threshold should be high risk"
        
        print("✅ Threshold value classification test passed")
    
    # ============ TEST COMPLETE PREDICTION ============
    
    def test_predict_backlog(self, predictor):
        """Test complete backlog prediction"""
        prediction = predictor.predict_backlog(70, 65, 60, 55)
        
        assert 'risk_score' in prediction, "Should have risk_score"
        assert 'risk_level' in prediction, "Should have risk_level"
        assert 'emoji' in prediction, "Should have emoji"
        assert prediction['risk_score'] == 38.25, "Risk score should be correct"
        assert prediction['risk_level'] == "Medium Risk", "Should be medium risk"
        
        print(f"✅ Complete prediction test passed: {prediction}")
    
    def test_predict_high_risk_subject(self, predictor):
        """Test prediction for high-risk subject"""
        prediction = predictor.predict_backlog(50, 45, 40, 35)
        
        assert prediction['risk_level'] == "High Risk", "Low marks should be high risk"
        assert prediction['emoji'] == "🔴", "Should have red emoji"
        print(f"✅ High risk prediction test passed")
    
    def test_predict_excellent_performance(self, predictor):
        """Test prediction for excellent performance"""
        prediction = predictor.predict_backlog(95, 92, 90, 88)
        
        assert prediction['risk_level'] == "Low Risk", "High marks should be low risk"
        assert prediction['emoji'] == "🟢", "Should have green emoji"
        print(f"✅ Excellent performance test passed")
    
    # ============ TEST PERFORMANCE ANALYSIS ============
    
    def test_analyze_performance(self, predictor):
        """Test overall performance analysis"""
        records = [
            {'attendance': 70, 'assignment_marks': 65, 'quiz_marks': 60, 'internal_marks': 55},
            {'attendance': 85, 'assignment_marks': 80, 'quiz_marks': 78, 'internal_marks': 75},
            {'attendance': 92, 'assignment_marks': 88, 'quiz_marks': 85, 'internal_marks': 82},
        ]
        
        analysis = predictor.analyze_performance(records)
        
        assert analysis['total_subjects'] == 3, "Should have 3 subjects"
        assert 'avg_attendance' in analysis, "Should calculate average attendance"
        assert 'avg_assignment' in analysis, "Should calculate average assignment"
        assert 'predictions' in analysis, "Should have predictions"
        assert len(analysis['predictions']) == 3, "Should have 3 predictions"
        
        print(f"✅ Performance analysis test passed")
        print(f"   Total Subjects: {analysis['total_subjects']}")
        print(f"   Avg Attendance: {analysis['avg_attendance']:.1f}%")
        print(f"   High Risk Count: {analysis['high_risk_count']}")
    
    def test_analyze_all_low_risk(self, predictor):
        """Test analysis when all subjects are low risk"""
        records = [
            {'attendance': 95, 'assignment_marks': 92, 'quiz_marks': 90, 'internal_marks': 88},
            {'attendance': 94, 'assignment_marks': 91, 'quiz_marks': 89, 'internal_marks': 87},
            {'attendance': 96, 'assignment_marks': 93, 'quiz_marks': 91, 'internal_marks': 89},
        ]
        
        analysis = predictor.analyze_performance(records)
        
        assert analysis['low_risk_count'] == 3, "All should be low risk"
        assert analysis['high_risk_count'] == 0, "Should have no high risk"
        assert analysis['overall_risk'] == "Low", "Overall risk should be low"
        
        print(f"✅ All low risk analysis test passed")
    
    def test_analyze_mixed_risk(self, predictor):
        """Test analysis with mixed risk levels"""
        records = [
            {'attendance': 50, 'assignment_marks': 45, 'quiz_marks': 40, 'internal_marks': 35},  # High
            {'attendance': 70, 'assignment_marks': 65, 'quiz_marks': 60, 'internal_marks': 55},  # Medium
            {'attendance': 90, 'assignment_marks': 88, 'quiz_marks': 85, 'internal_marks': 82},  # Low
        ]
        
        analysis = predictor.analyze_performance(records)
        
        assert analysis['low_risk_count'] == 1, "Should have 1 low risk"
        assert analysis['medium_risk_count'] == 1, "Should have 1 medium risk"
        assert analysis['high_risk_count'] == 1, "Should have 1 high risk"
        
        print(f"✅ Mixed risk analysis test passed")
    
    def test_overall_risk_calculation(self, predictor):
        """Test overall risk calculation"""
        # Mostly high risk
        predictions = [
            {'risk_level': 'High Risk'},
            {'risk_level': 'High Risk'},
            {'risk_level': 'Medium Risk'},
        ]
        overall = predictor._calculate_overall_risk(predictions)
        assert overall == "Critical", "More than 50% high risk should be critical"
        
        # Mix
        predictions = [
            {'risk_level': 'High Risk'},
            {'risk_level': 'Medium Risk'},
            {'risk_level': 'Low Risk'},
        ]
        overall = predictor._calculate_overall_risk(predictions)
        assert overall == "Medium", "One high risk should be medium"
        
        print(f"✅ Overall risk calculation test passed")
    
    def test_empty_records(self, predictor):
        """Test analysis with empty records"""
        analysis = predictor.analyze_performance([])
        
        assert analysis is None, "Should return None for empty records"
        
        print(f"✅ Empty records test passed")


# ============ TEST SUMMARY ============

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🤖 ML PREDICTOR MODULE TESTS")
    print("="*60)
    print("\nRun with: pytest tests/test_predictor.py -v")
    print("\nTest Coverage:")
    print("  ✅ Risk score calculation")
    print("  ✅ Risk level classification")
    print("  ✅ Complete predictions")
    print("  ✅ Performance analysis")
    print("  ✅ Edge cases")
    print("\n" + "="*60)
