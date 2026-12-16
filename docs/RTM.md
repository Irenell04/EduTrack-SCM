# EduTrack Requirements Traceability Matrix

## 1. Document Information

- CI ID: CI-017
- Document Name: Requirements Traceability Matrix
- Version: 1.0.0
- Project: EduTrack
- Responsible Role: Configuration Manager
- Last Updated: 16 December 2026
- Target Release: v1.1.0

## 2. Purpose

This document establishes traceability between
software requirements, system design, source
code, test cases and change requests.

## 3. Functional Requirements Traceability

| Requirement ID | Requirement | Design Component | Source Code | Test Cases | Related CR | Status |
|---|---|---|---|---|---|---|
| FR001 | User Authentication | Authentication Module | src/login.py | TC001, TC002, TC013, TC014 | CR-001 | Passed |
| FR002 | User Logout | Authentication Module | src/login.py | TC003 | None | Passed |
| FR003 | Portfolio Management | Portfolio Management Module | src/portfolio.py | TC004-TC007 | None | Passed |
| FR004 | Assessment Management | Assessment Management Module | src/assessment.py | TC008-TC010 | None | Passed |
| FR005 | View Academic Results | Results Management Module | src/results.py | TC011, TC012 | None | Passed |
| FR006 | Export Academic Results PDF | Results Management Module, UC008 | src/results.py | TC015-TC019 | CR-002 | Passed |

## 4. Non-Functional Requirements Traceability

| Requirement ID | Requirement | Design Component | Implementation | Verification | Related CR | Status |
|---|---|---|---|---|---|---|
| NFR001 | Response Time | Database and Performance Design | database/database.sql | TC020 | CR-003 | Partially Verified |
| NFR002 | Credential Protection | Authentication and Security Design | src/login.py | Code Review | None | Partially Verified |
| NFR003 | User-Friendly Interface | User Interface Design | Not implemented in prototype | Not tested | None | Not Verified |
| NFR004 | Role-Based Access Control | Security and Authorization Design | src/portfolio.py, src/assessment.py, src/results.py | TC007, TC010, TC016-TC018 | CR-002 | Partially Verified |

## 5. Rejected Change Request Traceability

| CR ID | Related Requirements | Decision | Implementation |
|---|---|---|---|
| CR-004 | FR001, FR005, NFR004 | Rejected | Not performed |

## 6. Verification Summary

- Functional Requirements: 6
- Functional Requirements Covered by Tests: 6
- Functional Requirements Test Coverage: 100%
- Total Automated Test Cases: 20
- Passed: 20
- Failed: 0
- Automated Test Pass Rate: 100%
- Verification Branch: develop
- Verification Evidence: Workflow #26

## 7. Limitations

The verification results apply to the
implemented EduTrack prototype.

Database index usage has been verified,
but actual response-time improvement has
not been measured.

Full production-level security, session
management and user interface usability
have not been verified.

The rejected CR-004 did not introduce any
implementation or requirement changes.
