# Project: EduTrack
# CI ID: CI-014
# Version: 1.0.2
# Change Request: CR-001, CR-003
# Responsible Role: QA Lead

import unittest
import sqlite3
from pathlib import Path

from src.login import login, logout
from src.portfolio import (
    create_portfolio,
    update_portfolio,
    portfolios
)
from src.assessment import (
    create_assessment,
    update_assessment,
    assessments
)
from src.results import view_results


class TestEduTrack(unittest.TestCase):

    def setUp(self):
        portfolios.clear()
        assessments.clear()

    # TC001 - Valid login
    def test_TC001_valid_login(self):
        self.assertEqual(
            login("student@example.com", "student123"),
            "Login successful"
        )

    # TC002 - Invalid password
    def test_TC002_invalid_login(self):
        self.assertEqual(
            login("student@example.com", "wrong123"),
            "Invalid email or password"
        )

    # TC003 - Logout
    def test_TC003_logout(self):
        self.assertEqual(
            logout(),
            "Logout successful"
        )

    # TC004 - Create portfolio
    def test_TC004_create_portfolio(self):
        self.assertEqual(
            create_portfolio(1, "Project", "Description"),
            "Portfolio created successfully"
        )

    # TC005 - Empty portfolio title
    def test_TC005_empty_title(self):
        self.assertEqual(
            create_portfolio(1, "", "Description"),
            "Title and content are required"
        )

    # TC006 - Update own portfolio
    def test_TC006_update_portfolio(self):
        create_portfolio(1, "Project", "Description")
        self.assertEqual(
            update_portfolio(1, 1, "Updated", "New content"),
            "Portfolio updated successfully"
        )

    # TC007 - Unauthorized portfolio update
    def test_TC007_unauthorized_portfolio(self):
        create_portfolio(1, "Project", "Description")
        self.assertEqual(
            update_portfolio(1, 2, "Updated", "New content"),
            "Access denied"
        )

    # TC008 - Create assessment
    def test_TC008_create_assessment(self):
        self.assertEqual(
            create_assessment(1, "Quiz", "Chapter 1"),
            "Assessment created successfully"
        )

    # TC009 - Update own assessment
    def test_TC009_update_assessment(self):
        create_assessment(1, "Quiz", "Chapter 1")
        self.assertEqual(
            update_assessment(1, 1, "Quiz 2", "Chapter 2"),
            "Assessment updated successfully"
        )

    # TC010 - Unauthorized assessment update
    def test_TC010_unauthorized_assessment(self):
        create_assessment(1, "Quiz", "Chapter 1")
        self.assertEqual(
            update_assessment(1, 2, "Quiz 2", "Chapter 2"),
            "Access denied"
        )

    # TC011 - View existing results
    def test_TC011_view_results(self):
        result = view_results(1)
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["student_id"], 1)
        self.assertEqual(result[0]["marks"], 85)

    # TC012 - No results found
    def test_TC012_no_results(self):
        self.assertEqual(
            view_results(3),
            "No results found"
        )

    def test_TC013_valid_lecturer_login(self):
        self.assertEqual(
            login("lecturer@example.com", "lecturer123"),
            "Login successful"
        )

    def test_TC014_case_sensitive_password(self):
        self.assertEqual(
            login("student@example.com", "STUDENT123"),
            "Invalid email or password"
        )

    def test_TC020_results_query_index(self):
        schema_path = (
            Path(__file__).resolve().parents[1]
            / "database" / "database.sql"
        )

        schema = schema_path.read_text(encoding="utf-8")

        with sqlite3.connect(
            ":memory:", cached_statements=0
        ) as conn:
            conn.executescript(schema)

            query = (
                "EXPLAIN QUERY PLAN SELECT * FROM results "
                "WHERE assessment_id = 1"
            )

            optimized_plan = conn.execute(query).fetchall()

            self.assertTrue(
                any(
                    "idx_results_assessment_id" in row[3]
                    for row in optimized_plan
                )
            )

            conn.execute(
                "DROP INDEX idx_results_assessment_id"
            )

            original_plan = conn.execute(query).fetchall()

            self.assertTrue(
                any("SCAN results" in row[3]
                    for row in original_plan)
            )

if __name__ == "__main__":
    unittest.main()
