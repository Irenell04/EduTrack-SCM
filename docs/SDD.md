# EduTrack Software Design Document (SDD)

## Configuration Information

- CI ID: CI-005
- Configuration Item: Software Design Document
- Version: 1.1.0
- Status: Approved
- Responsible Role: System / Security Architect

## 1. Introduction

### 1.1 Purpose

This document describes the software design of the
EduTrack Student Portfolio and Assessment Management
System based on the approved Software Requirements
Specification (CI-001).

### 1.2 Scope

The system supports user authentication, student
portfolio management, lecturer assessment management,
academic results viewing and PDF export of personal
academic results.

## 2. System Architecture

EduTrack adopts a three-tier architecture:

- Presentation Layer: Web user interface.
- Application Layer: Python application logic.
- Data Layer: Relational database.

Reference: [Architecture Diagram (CI-002)](Architecture.md)

## 3. System Module Design

### 3.1 Authentication Module

- Accepts user email and password.
- Validates user credentials.
- Establishes an authenticated session.
- Controls access according to user roles.
- Terminates the session during logout.

Related requirements: FR001, FR002.

### 3.2 Portfolio Management Module

- Allows students to create portfolios.
- Allows students to update their own portfolios.
- Validates portfolio information before saving.
- Prevents unauthorized portfolio modifications.

Related requirement: FR003.

### 3.3 Assessment Management Module

- Allows lecturers to create assessments.
- Allows lecturers to update authorized assessments.
- Validates assessment information.
- Restricts assessment management to lecturers.

Related requirement: FR004.

### 3.4 Results Management Module

- Retrieves academic results for students.
- Displays assessment marks and feedback.
- Restricts access to the student's own results.
- Allows authenticated students to export their own
  academic results as a PDF document.
- Verifies user role and record ownership before
  generating the PDF.
- Prevents unauthorized export of other students' results.

Related requirements: FR005, FR006.

## 4. Database Design

The system consists of four main entities:

- USER
- PORTFOLIO
- ASSESSMENT
- RESULT

Primary keys and foreign keys are used to maintain
data integrity and relationships between entities.

Reference: [Entity Relationship Diagram (CI-003)](ERD.md)

## 5. User Interface Design

The proposed system includes the following interfaces:

- Login Page
- Student Dashboard
- Portfolio Management Page
- Lecturer Dashboard
- Assessment Management Page
- Academic Results Page with PDF Export button

The interfaces should be simple, consistent and
user-friendly.

Reference: [Use Case Diagram (CI-004)](UseCase.md)

## 6. Security Design

The following security controls are proposed:

- Secure password hashing.
- Role-based access control.
- Input validation.
- Parameterized database queries.
- Secure session management.
- Ownership verification for personal records.
- Protection against unauthorized access.
- Authorization and ownership verification before PDF export.
- Prevention of unauthorized export of academic results.

## 7. Non-Functional Requirement Design

| Requirement | Design Approach |
|---|---|
| NFR001 | Efficient database queries and response-time testing. |
| NFR002 | Password hashing and secure authentication. |
| NFR003 | Simple and consistent user interfaces. |
| NFR004 | Role-based access control and authorization checks. |

## 8. Proposed Implementation Structure

| Module | Proposed File |
|---|---|
| Authentication | src/login.py |
| Portfolio Management | src/portfolio.py |
| Assessment Management | src/assessment.py |
| Results Management and PDF Export | src/results.py |
| Database | database/database.sql |
| System Configuration | config/config.json |

## 9. Requirement Traceability

| Requirement | Design Module | Proposed Source File |
|---|---|---|
| FR001 | Authentication | src/login.py |
| FR002 | Authentication | src/login.py |
| FR003 | Portfolio Management | src/portfolio.py |
| FR004 | Assessment Management | src/assessment.py |
| FR005 | Results Management | src/results.py |
| FR006 | Results Management and PDF Export | src/results.py |

## Approval

- Reviewed By: System/Security Architect
- Approved By: Project Manager
- Approval Date: 16 December 2026
- Approval Status: Approved
- Related Change Request: CR-002
- Approval Evidence: Pull Request #10
