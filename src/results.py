# Project: EduTrack
# CI ID: CI-013
# Version: 1.0.0
# Module: Academic Results
# Requirement: FR005

results = [
    {
        "result_id": 1,
        "student_id": 1,
        "assessment_id": 1,
        "marks": 85,
        "feedback": "Good performance"
    },
    {
        "result_id": 2,
        "student_id": 2,
        "assessment_id": 1,
        "marks": 75,
        "feedback": "Satisfactory performance"
    }
]


def view_results(student_id):
    student_results = []

    for result in results:
        if result["student_id"] == student_id:
            student_results.append(result.copy())

    if not student_results:
        return "No results found"

    return student_results
