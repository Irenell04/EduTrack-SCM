# Project: EduTrack
# CI ID: CI-007
# Version: 1.0.0
# Module: Portfolio Management
# Requirement: FR003

portfolios = {}


def create_portfolio(student_id, title, content):
    if not title.strip() or not content.strip():
        return "Title and content are required"

    portfolio_id = len(portfolios) + 1

    portfolios[portfolio_id] = {
        "student_id": student_id,
        "title": title,
        "content": content
    }

    return "Portfolio created successfully"


def update_portfolio(portfolio_id, student_id, title, content):
    if portfolio_id not in portfolios:
        return "Portfolio not found"

    if portfolios[portfolio_id]["student_id"] != student_id:
        return "Access denied"

    if not title.strip() or not content.strip():
        return "Title and content are required"

    portfolios[portfolio_id]["title"] = title
    portfolios[portfolio_id]["content"] = content

    return "Portfolio updated successfully"
