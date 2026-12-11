# EduTrack System Architecture

## Configuration Information

- CI ID: CI-002
- Configuration Item: Architecture Diagram
- Version: 1.0.0
- Status: Approved
- Responsible Role: System / Security Architect

## 1. Architecture Overview

EduTrack adopts a three-tier architecture consisting of
the Presentation Layer, Application Layer and Data Layer.

This architecture separates the user interface, business
logic and data management to improve maintainability,
security and scalability.

## 2. Architecture Diagram

```mermaid
flowchart TD
    S[Student] --> UI
    L[Lecturer] --> UI

    subgraph Presentation Layer
        UI[Web User Interface]
    end

    subgraph Application Layer
        AUTH[Authentication Module]
        PORT[Portfolio Management Module]
        ASS[Assessment Management Module]
        RES[Results Management Module]
    end

    subgraph Data Layer
        DB[(Relational Database)]
    end

    UI --> AUTH
    UI --> PORT
    UI --> ASS
    UI --> RES

    AUTH --> DB
    PORT --> DB
    ASS --> DB
    RES --> DB
```

## 3. Architecture Components

### 3.1 Presentation Layer

Provides interfaces for students and lecturers to
access the system and perform authorized activities.

### 3.2 Application Layer

- Authentication: Manages login and logout.
- Portfolio Management: Allows students to create
  and update portfolios.
- Assessment Management: Allows lecturers to create
  and update assessments.
- Results Management: Allows students to view
  academic results.

### 3.3 Data Layer

Stores user accounts, portfolios, assessments
and academic results in a relational database.

## 4. Security Considerations

- Password hashing.
- Role-based access control.
- Input validation.
- Secure session management.
- Protection against unauthorized data access.

## 5. Requirement Traceability

| Requirement | Architecture Component |
|---|---|
| FR001 | Authentication Module |
| FR002 | Authentication Module |
| FR003 | Portfolio Management Module |
| FR004 | Assessment Management Module |
| FR005 | Results Management Module |

## 6. Approval

- Reviewed by: QA Lead, Project Manager, Configuration Manager, Lead Developer
- Approved by: QA Lead, Project Manager, Configuration Manager, Lead Developer
- Approval date: 11/12/2026
