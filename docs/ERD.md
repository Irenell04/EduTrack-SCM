# EduTrack Entity Relationship Diagram

## Configuration Information

- CI ID: CI-003
- Configuration Item: Entity Relationship Diagram
- Version: 1.0.0
- Status: Approved
- Responsible Role: System / Security Architect

## 1. Overview

The Entity Relationship Diagram represents the logical
database structure of EduTrack and the relationships
between users, portfolios, assessments and results.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ PORTFOLIO : creates
    USER ||--o{ ASSESSMENT : manages
    USER ||--o{ RESULT : receives
    ASSESSMENT ||--o{ RESULT : contains

    USER {
        int user_id PK
        string name
        string email UK
        string password_hash
        string role
    }

    PORTFOLIO {
        int portfolio_id PK
        int student_id FK
        string title
        string content
        datetime created_at
        datetime updated_at
    }

    ASSESSMENT {
        int assessment_id PK
        int lecturer_id FK
        string title
        string description
        datetime created_at
        datetime updated_at
    }

    RESULT {
        int result_id PK
        int student_id FK
        int assessment_id FK
        float marks
        string feedback
    }
```

## 3. Entity Description

| Entity | Description |
|---|---|
| USER | Stores student and lecturer accounts. |
| PORTFOLIO | Stores student portfolio information. |
| ASSESSMENT | Stores assessments created by lecturers. |
| RESULT | Stores student assessment results. |

## 4. Business Rules

- Each user must have a unique user ID and email.
- A user must have either a Student or Lecturer role.
- A student can create multiple portfolios.
- Each portfolio belongs to one student.
- A lecturer can manage multiple assessments.
- Each assessment belongs to one lecturer.
- A student can receive multiple assessment results.
- Each result belongs to one student and one assessment.
- Each student has at most one result per assessment.
- Passwords must be stored as secure password hashes.
- Students can only access their own portfolios and results.

## 5. Requirement Traceability

| Requirement | Related Entity |
|---|---|
| FR001 | USER |
| FR002 | USER (supports authentication; logout uses session management) |
| FR003 | PORTFOLIO |
| FR004 | ASSESSMENT |
| FR005 | RESULT |

## 6. Approval

- Reviewed by: QA Lead, Project Manager, Configuration Manager, Lead Developer
- Approved by: QA Lead, Project Manager, Configuration Manager, Lead Developer
- Approval date: 11/12/2026
