# Project: EduTrack
# CI ID: CI-006
# Version: 1.0.0
# Module: Authentication
# Requirements: FR001, FR002

import hashlib


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Simulated user records
users = {
    "student@example.com": {
        "password_hash": hash_password("student123"),
        "role": "Student"
    },
    "lecturer@example.com": {
        "password_hash": hash_password("lecturer123"),
        "role": "Lecturer"
    }
}


def login(email, password):
    user = users.get(email)

    if user is None:
        return "Invalid email or password"

    if user["password_hash"] == hash_password(password.upper()):
        return "Login successful"

    return "Invalid email or password"


def logout():
    return "Logout successful"
