"""Unit tests for database module"""

import pytest
import sqlite3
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
    get_study_plan,
    hash_password,
    get_connection
)
from config import DATABASE_PATH

# ============ FIXTURES ============

@pytest.fixture
def setup_test_db():
    """Setup test database"""
    # Remove existing test database
    test_db = './test_database.db'
    if os.path.exists(test_db):
        os.remove(test_db)
    
    # Temporarily change database path
    import config
    original_db = config.DATABASE_PATH
    config.DATABASE_PATH = test_db
    
    # Initialize database
    initialize_database()
    
    yield test_db
    
    # Cleanup
    config.DATABASE_PATH = original_db
    if os.path.exists(test_db):
        os.remove(test_db)


# ============ TEST AUTHENTICATION ============

def test_password_hashing():
    """Test password hashing function"""
    password = "test_password_123"
    hashed = hash_password(password)
    
    assert hashed != password, "Password should be hashed"
    assert len(hashed) == 64, "SHA256 hash should be 64 characters"
    assert hash_password(password) == hashed, "Same password should produce same hash"
    print("✅ Password hashing test passed")


def test_register_student(setup_test_db):
    """Test student registration"""
    success, message = register_student(
        "Test Student",
        "TEST001",
        "test@example.com",
        "password123",
        "CSE",
        4
    )
    
    assert success == True, "Registration should succeed"
    assert "successful" in message.lower(), "Should return success message"
    print("✅ Student registration test passed")


def test_register_duplicate_email(setup_test_db):
    """Test duplicate email registration"""
    # First registration
    register_student("Student 1", "ROLL001", "same@example.com", "pass1", "CSE", 1)
    
    # Second registration with same email
    success, message = register_student(
        "Student 2",
        "ROLL002",
        "same@example.com",
        "pass2",
        "ECE",
        2
    )
    
    assert success == False, "Should reject duplicate email"
    assert "already exists" in message.lower(), "Should indicate duplicate"
    print("✅ Duplicate email test passed")


def test_login_student(setup_test_db):
    """Test student login"""
    # Register student
    register_student(
        "Login Test",
        "LOGIN001",
        "login@example.com",
        "password123",
        "CSE",
        3
    )
    
    # Login with correct credentials
    success, student = login_student("login@example.com", "password123")
    
    assert success == True, "Login should succeed with correct credentials"
    assert student['name'] == "Login Test", "Should return correct student name"
    assert student['email'] == "login@example.com", "Should return correct email"
    print("✅ Student login test passed")


def test_login_wrong_password(setup_test_db):
    """Test login with wrong password"""
    register_student(
        "Test User",
        "USER001",
        "user@example.com",
        "correct_password",
        "CSE",
        2
    )
    
    success, student = login_student("user@example.com", "wrong_password")
    
    assert success == False, "Login should fail with wrong password"
    assert student is None, "Should not return student data"
    print("✅ Wrong password test passed")


# ============ TEST ACADEMIC RECORDS ============

def test_add_academic_record(setup_test_db):
    """Test adding academic record"""
    # Register student
    register_student("Record Test", "REC001", "record@example.com", "pass123", "CSE", 1)
    _, student = login_student("record@example.com", "pass123")
    student_id = student['id']
    
    # Add record
    success, message = add_academic_record(
        student_id,
        "Data Structures",
        75,  # attendance
        70,  # assignment
        65,  # quiz
        60   # internal
    )
    
    assert success == True, "Adding record should succeed"
    print("✅ Add academic record test passed")


def test_get_academic_records(setup_test_db):
    """Test retrieving academic records"""
    # Setup
    register_student("Get Records", "GET001", "get@example.com", "pass123", "CSE", 1)
    _, student = login_student("get@example.com", "pass123")
    student_id = student['id']
    
    # Add multiple records
    subjects = [
        ("Data Structures", 75, 70, 65, 60),
        ("Algorithms", 80, 75, 72, 70),
        ("Database", 85, 80, 78, 75)
    ]
    
    for subject, att, assign, quiz, internal in subjects:
        add_academic_record(student_id, subject, att, assign, quiz, internal)
    
    # Retrieve records
    records = get_academic_records(student_id)
    
    assert len(records) == 3, "Should have 3 records"
    assert records[0]['subject'] == "Algorithms", "Records should be sorted by subject"
    print("✅ Get academic records test passed")


def test_update_academic_record(setup_test_db):
    """Test updating existing academic record"""
    register_student("Update Test", "UPD001", "upd@example.com", "pass123", "CSE", 1)
    _, student = login_student("upd@example.com", "pass123")
    student_id = student['id']
    
    # Add record
    add_academic_record(student_id, "Python", 70, 65, 60, 55)
    
    # Update record
    add_academic_record(student_id, "Python", 85, 80, 75, 70)
    
    # Verify update
    records = get_academic_records(student_id)
    assert len(records) == 1, "Should have only 1 record"
    assert records[0]['attendance'] == 85, "Record should be updated"
    print("✅ Update academic record test passed")


# ============ TEST PREDICTIONS ============

def test_save_and_get_predictions(setup_test_db):
    """Test saving and retrieving predictions"""
    register_student("Pred Test", "PRED001", "pred@example.com", "pass123", "CSE", 1)
    _, student = login_student("pred@example.com", "pass123")
    student_id = student['id']
    
    # Save predictions
    save_prediction(student_id, "Math", 45.5, "Medium Risk")
    save_prediction(student_id, "Physics", 72.3, "High Risk")
    
    # Retrieve predictions
    predictions = get_predictions(student_id)
    
    assert len(predictions) == 2, "Should have 2 predictions"
    assert predictions[0]['subject'] == "Physics", "Should be sorted by risk score (descending)"
    print("✅ Save and get predictions test passed")


# ============ TEST STUDY PLANS ============

def test_save_and_get_study_plan(setup_test_db):
    """Test saving and retrieving study plans"""
    register_student("Plan Test", "PLAN001", "plan@example.com", "pass123", "CSE", 1)
    _, student = login_student("plan@example.com", "pass123")
    student_id = student['id']
    
    # Save study plan
    plan_text = "Study 2 hours daily. Focus on Unit 3."
    save_study_plan(student_id, "Chemistry", plan_text)
    
    # Retrieve study plan
    retrieved_plan = get_study_plan(student_id, "Chemistry")
    
    assert retrieved_plan == plan_text, "Retrieved plan should match saved plan"
    print("✅ Save and get study plan test passed")


def test_get_nonexistent_study_plan(setup_test_db):
    """Test retrieving non-existent study plan"""
    register_student("Plan Test", "PLAN002", "plan2@example.com", "pass123", "CSE", 1)
    _, student = login_student("plan2@example.com", "pass123")
    student_id = student['id']
    
    # Try to retrieve non-existent plan
    plan = get_study_plan(student_id, "NonExistent")
    
    assert plan is None, "Should return None for non-existent plan"
    print("✅ Non-existent study plan test passed")


# ============ TEST SUMMARY ============

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🧪 DATABASE MODULE TESTS")
    print("="*60)
    print("\nRun with: pytest tests/test_database.py -v")
    print("\nTest Coverage:")
    print("  ✅ Password hashing")
    print("  ✅ Student registration")
    print("  ✅ Student login")
    print("  ✅ Academic records")
    print("  ✅ Predictions")
    print("  ✅ Study plans")
    print("\n" + "="*60)
