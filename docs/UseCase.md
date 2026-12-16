# EduTrack UML Use Case Diagram

## Configuration Information

- CI ID: CI-004
- Configuration Item: UML Use Case Diagram
- Version: 1.1.0
- Status: Approved
- Responsible Role: System / Security Architect

## 1. Overview

The Use Case Diagram illustrates the interactions
between the users and the EduTrack system.

The system consists of two main actors: Student
and Lecturer.

## 2. Use Case Diagram

```mermaid
flowchart LR
    S[Student]
    L[Lecturer]

    subgraph EduTrack System
        UC01([Login])
        UC02([Logout])
        UC03([Create Portfolio])
        UC04([Update Portfolio])
        UC05([Create Assessment])
        UC06([Update Assessment])
        UC07([View Results])
        UC08([Export Academic Results PDF])
    end

    S --- UC01
    S --- UC02
    S --- UC03
    S --- UC04
    S --- UC07
    S --- UC08

    L --- UC01
    L --- UC02
    L --- UC05
    L --- UC06
```

## 3. Actor Description

| Actor | Description |
|---|---|
| Student | Manages personal portfolios, views academic results and exports academic results in PDF format. |
| Lecturer | Creates and updates assessments. |

## 4. Use Case Description

| Use Case ID | Use Case | Actor | Description |
|---|---|---|---|
| UC001 | Login | Student, Lecturer | Access the system using valid credentials. |
| UC002 | Logout | Student, Lecturer | Securely terminate the current session. |
| UC003 | Create Portfolio | Student | Create a new personal portfolio. |
| UC004 | Update Portfolio | Student | Modify an existing personal portfolio. |
| UC005 | Create Assessment | Lecturer | Create a new assessment. |
| UC006 | Update Assessment | Lecturer | Modify an existing authorized assessment. |
| UC007 | View Results | Student | View personal academic results. |
| UC008 | Export Academic Results (PDF) | Student | Export personal academic results as a PDF document. |

## 5. Requirement Traceability

| Requirement ID | Use Case ID |
|---|---|
| FR001 | UC001 |
| FR002 | UC002 |
| FR003 | UC003, UC004 |
| FR004 | UC005, UC006 |
| FR005 | UC007 |
| FR006 | UC008 |

## 6. Security Considerations

- Users must be authenticated before accessing
  protected system functions.
- Students can only manage their own portfolios.
- Students can only view and export their own academic results.
- Only authorized lecturers can manage assessments.
- Logout must terminate the authenticated session.

## Approval

- Reviewed By: System/Security Architect
- Approved By: Project Manager
- Approval Date: 16 December 2026
- Approval Status: Approved
- Related Change Request: CR-002
- Approval Evidence: Pull Request #10
