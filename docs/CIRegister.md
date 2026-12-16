# EduTrack Configuration Item Register

## 1. Configuration Information

- Project: EduTrack
- Configuration Manager: Idzham Danial
- Last Updated: 11/12/2026

## 2. Configuration Item Register

| CI ID | Configuration Item | File Path | Version | Owner | Status |
|---|---|---|---|---|---|
| CI-001 | Software Requirements Specification | docs/SRS.md | 1.0.0 | Lead Developer | Baselined |
| CI-002 | Architecture Diagram | docs/Architecture.md | 1.0.0 | Architect | Baselined |
| CI-003 | Entity Relationship Diagram | docs/ERD.md | 1.0.0 | Architect | Baselined |
| CI-004 | UML Use Case Diagram | docs/UseCase.md | 1.0.0 | Architect | Baselined |
| CI-005 | Software Design Document | docs/SDD.md | 1.0.0 | Architect | Baselined |
| CI-006 | Authentication Module | src/login.py | 1.0.0 | Lead Developer | Verified |
| CI-007 | Portfolio Module | src/portfolio.py | 1.0.0 | Lead Developer | Baselined |
| CI-008 | Assessment Module | src/assessment.py | 1.0.0 | Lead Developer | Baselined |
| CI-009 | Database Script | database/database.sql | 1.0.0 | Lead Developer | Baselined |
| CI-010 | System Configuration | config/config.json | 1.0.0 | Lead Developer | Baselined |
| CI-011 | Test Cases and Results | tests/TestCases.md | 1.0.1 | QA Lead | Verified |
| CI-012 | Release Notes | releases/ReleaseNotes.md | 1.0.0 | Configuration Manager | Baselined |
| CI-013 | Academic Results Module | src/results.py | 1.0.0 | Lead Developer | Baselined |
| CI-014 | Automated Test Script | tests/test_edutrack.py | 1.0.1 | QA Lead | Verified |
| CI-015 | GitHub Actions CI Pipeline | .github/workflows/ci.yml | 1.0.0 | QA Lead | Baselined |

## 3. Naming Convention

- Configuration Item ID: CI-XXX
- Change Request ID: CR-XXX
- Version format: MAJOR.MINOR.PATCH
- Document format: .md
- Source code format: .py
- Database script format: .sql
- Configuration file format: .json

## 4. Baseline Register

| Baseline | Tag | Status |
|---|---|---|
| Requirement Baseline | v1.0.0-req | Established |
| Design Baseline | v1.0.0-des | Established |
| Product Baseline | v1.0.0-prod | Established |

## 5. Configuration Control

All configuration items must be maintained under
version control. Changes to baselined items must
follow the formal configuration change control
process.

## Configuration Change History

| CR ID | Affected CIs | Description | Status |
|---|---|---|---|
| CR-001 | CI-006, CI-011, CI-014 | Simulated authentication defect correction and additional regression tests | Verified |
