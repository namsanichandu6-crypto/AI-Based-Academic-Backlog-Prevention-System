from .database import (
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
from .ai_recommendation import generate_study_plan, get_weak_subjects_analysis

__all__ = [
    'initialize_database',
    'register_student',
    'login_student',
    'get_student_data',
    'add_academic_record',
    'get_academic_records',
    'save_prediction',
    'get_predictions',
    'save_study_plan',
    'get_study_plan',
    'generate_study_plan',
    'get_weak_subjects_analysis'
]