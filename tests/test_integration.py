"""Integration tests for the complete application"""

import pytest
import os
from utils.database import (
    initialize_database,
    register_student,
    login_student,
    add_academic_record,
    get_academic_records,
    save_prediction,
    get_predictions,
    save_study_plan,
    get_study_plan
)
from models.predictor import BacklogPredictor


class TestIntegration:
    """Integration tests for complete workflow"""
    
    @pytest.fixture
    def setup_integration(self):
        """Setup integration test environment"""
        # Use test database
        test_db = './test_integration.db'
        if os.path.exists(test_db):
            os.remove(test_db)
        
        import config
        original_db = config.DATABASE_PATH
        config.DATABASE_PATH = test_db
        
        initialize_database()
        
        yield test_db
        
        config.DATABASE_PATH = original_db
        if os.path.exists(test_db):
            os.remove(test_db)
    
    def test_complete_student_workflow(self, setup_integration):
        """Test complete student workflow from registration to predictions"""
        print("\n" + "="*60)
        print("📋 COMPLETE STUDENT WORKFLOW TEST")
        print("="*60)
        
        # Step 1: Register student
        print("\n1️⃣  Registering student...")
        success, msg = register_student(
            "Rahul Kumar",
            "CSE2021001",
            "rahul.kumar@college.edu",
            "password123",
            "CSE",
            4
        )
        assert success, "Registration should succeed"
        print(f"   ✅ {msg}")
        
        # Step 2: Login student
        print("\n2️⃣  Logging in student...")
        success, student = login_student("rahul.kumar@college.edu", "password123")
        assert success, "Login should succeed"
        student_id = student['id']
        print(f"   ✅ Logged in as: {student['name']} (ID: {student_id})")
        
        # Step 3: Add academic records
        print("\n3️⃣  Adding academic records...")
        subjects_data = [
            ("Data Structures", 70, 65, 60, 55),
            ("Database Systems", 75, 70, 68, 65),
            ("Web Development", 85, 80, 78, 75),
            ("Operating Systems", 68, 62, 58, 52),
        ]
        
        predictor = BacklogPredictor()
        
        for subject, att, assign, quiz, internal in subjects_data:
            add_academic_record(student_id, subject, att, assign, quiz, internal)
            pred = predictor.predict_backlog(att, assign, quiz, internal)
            save_prediction(student_id, subject, pred['risk_score'], pred['risk_level'])
            print(f"   ✅ {subject}: {pred['emoji']} {pred['risk_level']} (Score: {pred['risk_score']})")
        
        # Step 4: Retrieve and verify records
        print("\n4️⃣  Verifying records...")
        records = get_academic_records(student_id)
        assert len(records) == 4, "Should have 4 records"
        print(f"   ✅ Retrieved {len(records)} academic records")
        
        # Step 5: Get predictions
        print("\n5️⃣  Getting predictions...")
        predictions = get_predictions(student_id)
        assert len(predictions) == 4, "Should have 4 predictions"
        print(f"   ✅ Retrieved {len(predictions)} predictions")
        
        # Analyze performance
        print("\n6️⃣  Analyzing overall performance...")
        analysis = predictor.analyze_performance(records)
        print(f"   📊 Total Subjects: {analysis['total_subjects']}")
        print(f"   📊 Avg Attendance: {analysis['avg_attendance']:.1f}%")
        print(f"   📊 Avg Assignment: {analysis['avg_assignment']:.1f}/100")
        print(f"   📊 Avg Quiz: {analysis['avg_quiz']:.1f}/100")
        print(f"   📊 Avg Internal: {analysis['avg_internal']:.1f}/100")
        print(f"   📊 Risk Distribution:")
        print(f"      🟢 Low Risk: {analysis['low_risk_count']}")
        print(f"      🟡 Medium Risk: {analysis['medium_risk_count']}")
        print(f"      🔴 High Risk: {analysis['high_risk_count']}")
        print(f"   📊 Overall Risk: {analysis['overall_risk']}")
        
        # Step 7: Save study plans
        print("\n7️⃣  Saving study plans...")
        high_risk_subjects = [p['subject'] for p in predictions if p['risk_level'] == "High Risk"]
        for subject in high_risk_subjects:
            study_plan = f"Daily study plan for {subject}: 2.5 hours/day"
            save_study_plan(student_id, subject, study_plan)
            retrieved_plan = get_study_plan(student_id, subject)
            assert retrieved_plan == study_plan, "Study plan should match"
            print(f"   ✅ Study plan saved for {subject}")
        
        print("\n" + "="*60)
        print("✅ COMPLETE WORKFLOW TEST PASSED!")
        print("="*60)
    
    def test_multiple_students(self, setup_integration):
        """Test system with multiple students"""
        print("\n" + "="*60)
        print("👥 MULTIPLE STUDENTS TEST")
        print("="*60)
        
        students_data = [
            ("Alice Johnson", "CSE2021001", "alice@college.edu", "pass1"),
            ("Bob Smith", "CSE2021002", "bob@college.edu", "pass2"),
            ("Carol White", "ECE2021001", "carol@college.edu", "pass3"),
        ]
        
        print("\n1️⃣  Registering multiple students...")
        for name, roll_no, email, password in students_data:
            success, _ = register_student(name, roll_no, email, password, "CSE", 3)
            assert success, f"Registration for {name} should succeed"
            print(f"   ✅ {name} registered")
        
        print("\n2️⃣  Adding data for each student...")
        predictor = BacklogPredictor()
        
        for name, roll_no, email, password in students_data:
            success, student = login_student(email, password)
            assert success, f"Login for {name} should succeed"
            student_id = student['id']
            
            # Add records
            add_academic_record(student_id, "Python", 80, 75, 72, 70)
            add_academic_record(student_id, "Java", 70, 65, 60, 55)
            
            # Get records
            records = get_academic_records(student_id)
            assert len(records) == 2, f"{name} should have 2 records"
            
            print(f"   ✅ Data added for {name}")
        
        print("\n" + "="*60)
        print("✅ MULTIPLE STUDENTS TEST PASSED!")
        print("="*60)
    
    def test_data_persistence(self, setup_integration):
        """Test data persistence across operations"""
        print("\n" + "="*60)
        print("💾 DATA PERSISTENCE TEST")
        print("="*60)
        
        print("\n1️⃣  Creating initial data...")
        register_student("Test User", "TEST001", "test@test.com", "pass", "CSE", 1)
        _, student = login_student("test@test.com", "pass")
        student_id = student['id']
        
        add_academic_record(student_id, "Subject1", 75, 70, 65, 60)
        add_academic_record(student_id, "Subject2", 85, 80, 78, 75)
        
        print("   ✅ Initial data created")
        
        print("\n2️⃣  Retrieving data after creation...")
        records1 = get_academic_records(student_id)
        assert len(records1) == 2, "Should have 2 records"
        print(f"   ✅ Retrieved {len(records1)} records after creation")
        
        print("\n3️⃣  Adding more data...")
        add_academic_record(student_id, "Subject3", 90, 88, 85, 82)
        
        print("\n4️⃣  Verifying all data persists...")
        records2 = get_academic_records(student_id)
        assert len(records2) == 3, "Should have 3 records after adding"
        print(f"   ✅ All data persisted correctly ({len(records2)} total)")
        
        print("\n" + "="*60)
        print("✅ DATA PERSISTENCE TEST PASSED!")
        print("="*60)


# ============ TEST SUMMARY ============

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🔗 INTEGRATION TESTS")
    print("="*60)
    print("\nRun with: pytest tests/test_integration.py -v -s")
    print("\nTest Coverage:")
    print("  ✅ Complete student workflow")
    print("  ✅ Multiple students")
    print("  ✅ Data persistence")
    print("  ✅ End-to-end scenarios")
    print("\n" + "="*60)
