# Software Requirements Specification (SRS)

## Document Information

- Project: EduTrack
- Configuration Item ID: CI-001
- Version: 1.1.0
- Status: Approved
## 1. Introduction

EduTrack is a Student Portfolio and Assessment
Management System designed to support students
and lecturers in managing academic portfolios,
assessments and academic results.

## 2. User Requirements

- UR-001: Users shall be able to access the system
  using their registered credentials.
- UR-002: Students shall be able to manage their
  academic portfolios.
- UR-003: Lecturers shall be able to manage
  student assessments.
- UR-004: Students shall be able to view and export their academic results in PDF format.

## 3. Functional Requirements

- FR-001: The system shall authenticate users
  using valid credentials.
- FR-002: The system shall allow users to log out.
- FR-003: The system shall allow students to
  create and update portfolio records.
- FR-004: The system shall allow lecturers to
  create and update assessment records.
- FR-005: The system shall allow students to
  view their academic results.
- FR-006: The system shall allow authenticated students to export their own academic results as a PDF document. |

## 4. Non-Functional Requirements

- NFR-001: The system shall respond to normal
  user requests within three seconds.
- NFR-002: The system shall protect user
  credentials from unauthorized access.
- NFR-003: The system shall provide a simple
  and user-friendly interface.
- NFR-004: The system shall restrict access
  according to user roles.

## Approval

- Reviewed By: System/Security Architect
- Approved By: Project Manager
- Approval Date: 16 December 2026
- Approval Status: Approved
- Related Change Request: CR-002
- Approval Evidence: Pull Request #10

## Revision History

| Version | Change Request | Description |
|---|---|---|
| 1.0.0 | Initial Baseline | Original approved requirements |
| 1.1.0 | CR-002 | Updated UR004 and added FR006 for PDF export functionality |
