"""Unit tests for AI recommendation module"""

import pytest
from utils.ai_recommendation import (
    generate_fallback_recommendation,
)


class TestAIRecommendation:
    """Test suite for AI recommendation module"""
    
    def test_fallback_recommendation_high_risk(self):
        """Test fallback recommendation for high risk subject"""
        print("\n1️⃣  Testing high-risk subject fallback...")
        
        recommendation = generate_fallback_recommendation(
            "Data Structures",
            72.5,
            "High Risk",
            70, 65, 60, 55
        )
        
        assert recommendation is not None, "Should return recommendation"
        assert "Data Structures" in recommendation.upper(), "Should mention subject"
        assert "3" in recommendation, "Should suggest 3 hours for high risk"
        assert "CRITICAL" in recommendation, "Should indicate critical status"
        
        print("   ✅ High-risk recommendation generated")
        print(f"   ✅ Contains study hours: 3 hours/day")
        print(f"   ✅ Status: CRITICAL")
    
    def test_fallback_recommendation_medium_risk(self):
        """Test fallback recommendation for medium risk subject"""
        print("\n2️⃣  Testing medium-risk subject fallback...")
        
        recommendation = generate_fallback_recommendation(
            "Algorithms",
            45.0,
            "Medium Risk",
            75, 70, 68, 65
        )
        
        assert recommendation is not None, "Should return recommendation"
        assert "Algorithms" in recommendation.upper(), "Should mention subject"
        assert "2.5" in recommendation, "Should suggest 2.5 hours for medium risk"
        assert "MEDIUM" in recommendation, "Should indicate medium status"
        
        print("   ✅ Medium-risk recommendation generated")
        print(f"   ✅ Contains study hours: 2.5 hours/day")
        print(f"   ✅ Status: MEDIUM")
    
    def test_fallback_recommendation_low_risk(self):
        """Test fallback recommendation for low risk subject"""
        print("\n3️⃣  Testing low-risk subject fallback...")
        
        recommendation = generate_fallback_recommendation(
            "Web Development",
            15.0,
            "Low Risk",
            90, 88, 85, 82
        )
        
        assert recommendation is not None, "Should return recommendation"
        assert "Web Development" in recommendation.upper(), "Should mention subject"
        assert "1.5" in recommendation, "Should suggest 1.5 hours for low risk"
        assert "LOW" in recommendation, "Should indicate low status"
        
        print("   ✅ Low-risk recommendation generated")
        print(f"   ✅ Contains study hours: 1.5 hours/day")
        print(f"   ✅ Status: LOW")
    
    def test_recommendation_structure(self):
        """Test that recommendation has all required sections"""
        print("\n4️⃣  Testing recommendation structure...")
        
        recommendation = generate_fallback_recommendation(
            "Mathematics",
            50.0,
            "Medium Risk",
            72, 68, 65, 60
        )
        
        # Check for required sections
        required_sections = [
            "PERSONALIZED STUDY PLAN",
            "RISK ASSESSMENT",
            "DAILY STUDY RECOMMENDATION",
            "KEY FOCUS AREAS",
            "REVISION SCHEDULE",
            "PRACTICE STRATEGY",
            "EXAM PREPARATION TIPS",
            "MOTIVATIONAL NOTE"
        ]
        
        recommendation_upper = recommendation.upper()
        
        for section in required_sections:
            assert section in recommendation_upper, f"Should contain {section}"
            print(f"   ✅ Contains: {section}")
    
    def test_recommendation_contains_advice(self):
        """Test that recommendation contains practical advice"""
        print("\n5️⃣  Testing recommendation advice content...")
        
        recommendation = generate_fallback_recommendation(
            "Physics",
            60.0,
            "High Risk",
            65, 60, 55, 50
        )
        
        # Check for practical advice keywords
        advice_keywords = [
            "study",
            "practice",
            "exam",
            "revision",
            "focus",
            "time"
        ]
        
        recommendation_lower = recommendation.lower()
        
        for keyword in advice_keywords:
            assert keyword in recommendation_lower, f"Should contain {keyword}"
            print(f"   ✅ Contains advice about: {keyword}")
    
    def test_different_subjects(self):
        """Test recommendations for different subjects"""
        print("\n6️⃣  Testing recommendations for different subjects...")
        
        subjects = [
            "Data Structures",
            "Calculus",
            "Chemistry",
            "English Literature",
            "History"
        ]
        
        for subject in subjects:
            recommendation = generate_fallback_recommendation(
                subject,
                45.0,
                "Medium Risk",
                70, 65, 60, 55
            )
            
            assert subject.upper() in recommendation.upper(), f"Should mention {subject}"
            print(f"   ✅ Recommendation generated for {subject}")
    
    def test_edge_case_values(self):
        """Test recommendations with edge case values"""
        print("\n7️⃣  Testing edge case values...")
        
        # Very high risk
        rec1 = generate_fallback_recommendation(
            "Subject1", 95.0, "High Risk", 30, 25, 20, 15
        )
        assert rec1 is not None, "Should handle very high risk"
        print("   ✅ Very high risk handled")
        
        # Very low risk
        rec2 = generate_fallback_recommendation(
            "Subject2", 5.0, "Low Risk", 98, 96, 94, 92
        )
        assert rec2 is not None, "Should handle very low risk"
        print("   ✅ Very low risk handled")
        
        # Exact threshold
        rec3 = generate_fallback_recommendation(
            "Subject3", 30.0, "Low Risk", 80, 75, 70, 65
        )
        assert rec3 is not None, "Should handle threshold value"
        print("   ✅ Threshold value handled")
    
    def test_recommendation_length(self):
        """Test that recommendations have reasonable length"""
        print("\n8️⃣  Testing recommendation length...")
        
        recommendation = generate_fallback_recommendation(
            "TestSubject",
            50.0,
            "Medium Risk",
            70, 65, 60, 55
        )
        
        min_length = 500  # Minimum expected length
        max_length = 3000  # Maximum expected length
        
        assert len(recommendation) >= min_length, f"Recommendation too short (< {min_length})"
        assert len(recommendation) <= max_length, f"Recommendation too long (> {max_length})"
        
        print(f"   ✅ Recommendation length: {len(recommendation)} characters")
        print(f"   ✅ Within expected range ({min_length}-{max_length})")


# ============ TEST SUMMARY ============

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🤖 AI RECOMMENDATION MODULE TESTS")
    print("="*60)
    print("\nRun with: pytest tests/test_ai.py -v -s")
    print("\nTest Coverage:")
    print("  ✅ High-risk recommendations")
    print("  ✅ Medium-risk recommendations")
    print("  ✅ Low-risk recommendations")
    print("  ✅ Recommendation structure")
    print("  ✅ Content quality")
    print("  ✅ Edge cases")
    print("\n" + "="*60)
