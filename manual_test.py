#!/usr/bin/env python
"""Manual testing script for the application"""

import os
import sys
from utils.database import (
    initialize_database,
    register_student,
    login_student,
    add_academic_record,
    get_academic_records,
    save_prediction,
    get_predictions
)
from models.predictor import BacklogPredictor

def main():
    """Run manual tests"""
    print("\n" + "="*70)
    print("🧪 MANUAL APPLICATION TEST")
    print("="*70)
    
    # Initialize database
    print("\n1️⃣  Initializing database...")
    initialize_database()
    print("   ✅ Database initialized")
    
    # Create predictor
    print("\n2️⃣  Initializing ML predictor...")
    predictor = BacklogPredictor()
    print("   ✅ Predictor initialized")
    
    # Register student
    print("\n3️⃣  Registering test student...")
    success, msg = register_student(
        "Test Student",
        "TEST2024001",
        "test.student@example.com",
        "TestPassword123",
        "CSE",
        4
    )
    print(f"   ✅ {msg}")
    
    # Login
    print("\n4️⃣  Logging in...")
    success, student = login_student("test.student@example.com", "TestPassword123")
    student_id = student['id']
    print(f"   ✅ Logged in as: {student['name']}")
    print(f"   ✅ Student ID: {student_id}")
    
    # Add records
    print("\n5️⃣  Adding academic records...")
    subjects = [
        ("Data Structures", 70, 65, 60, 55),
        ("Algorithms", 75, 70, 68, 65),
        ("Database Systems", 80, 75, 72, 70),
        ("Operating Systems", 85, 82, 80, 78),
        ("Web Development", 90, 88, 86, 84),
    ]
    
    for subject, att, assign, quiz, internal in subjects:
        add_academic_record(student_id, subject, att, assign, quiz, internal)
        pred = predictor.predict_backlog(att, assign, quiz, internal)
        save_prediction(student_id, subject, pred['risk_score'], pred['risk_level'])
        print(f"   ✅ {subject}: {pred['emoji']} {pred['risk_level']} (Score: {pred['risk_score']})")
    
    # Retrieve records
    print("\n6️⃣  Retrieving all records...")
    records = get_academic_records(student_id)
    print(f"   ✅ Retrieved {len(records)} records")
    
    # Get predictions
    print("\n7️⃣  Getting all predictions...")
    predictions = get_predictions(student_id)
    print(f"   ✅ Retrieved {len(predictions)} predictions")
    
    # Analyze performance
    print("\n8️⃣  Analyzing overall performance...")
    analysis = predictor.analyze_performance(records)
    
    print(f"\n   📊 PERFORMANCE SUMMARY:")
    print(f"   ├─ Total Subjects: {analysis['total_subjects']}")
    print(f"   ├─ Average Attendance: {analysis['avg_attendance']:.1f}%")
    print(f"   ├─ Average Assignment: {analysis['avg_assignment']:.1f}/100")
    print(f"   ├─ Average Quiz: {analysis['avg_quiz']:.1f}/100")
    print(f"   ├─ Average Internal: {analysis['avg_internal']:.1f}/100")
    print(f"   └─ Overall Risk: {analysis['overall_risk']}")
    
    print(f"\n   🎯 RISK DISTRIBUTION:")
    print(f"   ├─ 🟢 Low Risk: {analysis['low_risk_count']}")
    print(f"   ├─ 🟡 Medium Risk: {analysis['medium_risk_count']}")
    print(f"   └─ 🔴 High Risk: {analysis['high_risk_count']}")
    
    # Test risk calculation
    print("\n9️⃣  Testing risk calculation formula...")
    test_cases = [
        (100, 100, 100, 100, "Perfect scores"),
        (0, 0, 0, 0, "All zeros"),
        (75, 70, 65, 60, "Average performance"),
    ]
    
    for att, assign, quiz, internal, description in test_cases:
        score = predictor.calculate_risk_score(att, assign, quiz, internal)
        level, emoji = predictor.classify_risk_level(score)
        print(f"   ✅ {description}: Score={score}, Level={emoji} {level}")
    
    # Final summary
    print("\n" + "="*70)
    print("✅ MANUAL TEST COMPLETED SUCCESSFULLY")
    print("="*70)
    
    print("\n📝 NEXT STEPS:")
    print("   1. Run Streamlit: streamlit run app.py")
    print("   2. Run pytest: pytest tests/ -v")
    print("   3. Check documentation: README.md")
    
    print("\n" + "="*70 + "\n")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
