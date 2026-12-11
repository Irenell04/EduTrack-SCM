# Project: EduTrack
# CI ID: CI-008
# Version: 1.0.0
# Module: Assessment Management
# Requirement: FR004

assessments = {}


def create_assessment(lecturer_id, title, description):
    if not title.strip() or not description.strip():
        return "Title and description are required"

    assessment_id = len(assessments) + 1

    assessments[assessment_id] = {
        "lecturer_id": lecturer_id,
        "title": title,
        "description": description
    }

    return "Assessment created successfully"


def update_assessment(assessment_id, lecturer_id, title, description):
    if assessment_id not in assessments:
        return "Assessment not found"

    if assessments[assessment_id]["lecturer_id"] != lecturer_id:
        return "Access denied"

    if not title.strip() or not description.strip():
        return "Title and description are required"

    assessments[assessment_id]["title"] = title
    assessments[assessment_id]["description"] = description

    return "Assessment updated successfully"
