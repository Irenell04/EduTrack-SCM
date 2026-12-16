# EduTrack Configuration Item Register

## 1. Configuration Information

- Project: EduTrack
- Configuration Manager: Idzham Danial
- Last Updated: 11/12/2026

## 2. Configuration Item Register

| CI ID | Configuration Item | File Path | Version | Responsible Role | Status |
|---|---|---|---|---|---|
| CI-001 | Software Requirements Specification | docs/SRS.md | 1.1.0 | Lead Developer | Verified |
| CI-002 | Architecture Diagram | docs/Architecture.md | 1.0.0 | System/Security Architect | Baselined |
| CI-003 | Entity Relationship Diagram | docs/ERD.md | 1.0.0 | System/Security Architect | Baselined |
| CI-004 | UML Use Case Diagram | docs/UseCase.md | 1.1.0 | System/Security Architect | Verified |
| CI-005 | Software Design Document | docs/SDD.md | 1.1.0 | System/Security Architect | Verified |
| CI-006 | Authentication Module | src/login.py | 1.0.0 | Lead Developer | Verified |
| CI-007 | Portfolio Module | src/portfolio.py | 1.0.0 | Lead Developer | Baselined |
| CI-008 | Assessment Module | src/assessment.py | 1.0.0 | Lead Developer | Baselined |
| CI-009 | Database Script | database/database.sql | 1.0.1 | Lead Developer | Verified |
| CI-010 | System Configuration | config/config.json | 1.1.0 | Lead Developer | Verified |
| CI-011 | Test Cases and Results | tests/TestCases.md | 1.1.0 | QA Lead | Verified |
| CI-012 | Release Notes | releases/ReleaseNotes.md | 1.0.0 | Configuration Manager | Approved |
| CI-013 | Academic Results Module | src/results.py | 1.1.0 | Lead Developer | Verified |
| CI-014 | Automated Test Script | tests/test_edutrack.py | 1.1.0 | QA Lead | Verified |
| CI-015 | GitHub Actions CI Pipeline | .github/workflows/ci.yml | 1.0.0 | QA Lead | Baselined |
| CI-016 | Change Status Tracking Log | docs/ChangeLog.md | 1.0.0 | Project Manager | Created |
| CI-017 | Requirements Traceability Matrix | docs/RTM.md | 1.0.0 | Configuration Manager | Created |
| CI-018 | Configuration Status Accounting Report | docs/CSAReport.md | 1.1.0 | Configuration Manager | Approved |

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

| CR ID | Change Description | Affected CIs | Version Changes | Verification Evidence | Status |
|---|---|---|---|---|---|
| CR-001 | Fix Login Authentication Bug | CI-006, CI-011, CI-014 | CI-006 retained at 1.0.0; CI-011 and CI-014 updated to 1.0.1 | PR #8, Workflow #12, 14/14 Passed | Closed |
| CR-002 | Add PDF Export Feature | CI-001, CI-004, CI-005, CI-010, CI-011, CI-013, CI-014 | Updated to 1.1.0 | PR #10, Workflow #16 and #26 | Closed |
| CR-003 | Optimize Database Query Performance | CI-009, CI-011, CI-014 | CI-009 updated to 1.0.1; CI-011 and CI-014 reconciled to 1.1.0 | PR #12, Workflow #18, #24 and #26 | Closed |
| CR-004 | Allow Public Access to Student Academic Results | CI-001, CI-004, CI-005, CI-006, CI-010, CI-011, CI-013, CI-014 (Potentially affected) | No version changes | CCB rejection decision (0 Approve, 5 Reject) | Rejected and Closed |

### Configuration Status Update

- Update Date: 16 December 2026
- Updated By: Configuration Manager
- Target Release: v1.1.0
- Verification Evidence: Workflow #26
- Regression Testing Result: 20/20 Passed
- Existing Product Baseline: v1.0.0-prod (Unchanged)

### Change Request Summary

- Total Change Requests: 4
- Approved: 3
- Rejected: 1
- Implemented: 3
- Verified: 3
- Closed: 4
- Outstanding: 0

### Release Preparation Status

- Target Release: v1.1.0
- Change Status Tracking Log: Completed
- Requirements Traceability Matrix: Completed
- CSA Report v1.1.0: Approved
- Release Notes v1.1.0: Approved
- Management Approval: Completed
- Approval Date: 16 December 2026
- Final Release Integration: Pending
- Release Tag v1.1.0: Pending

All approved changes have been implemented
and verified through automated regression
testing.

The configuration documents have been
reviewed and approved for release v1.1.0,
subject to successful final integration.

### Final Release Establishment Record

| Release Information | Details |
|---|---|
| Release Version | v1.1.0 |
| Release Date | 16 December 2026 |
| Release Branch | main |
| Release Commit | b37a71b |
| Release Pull Request | #14 |
| Pre-Merge Workflow | #45 |
| Post-Merge Workflow | #47 |
| Automated Testing | 20/20 Passed |
| Management Approval | Completed |
| QA Verification | Completed |
| Release Status | Established |
| Released By | Configuration Manager |

The updated product release v1.1.0 has been
successfully established.

All approved change requests have been
implemented and verified. All four change
requests are formally closed.

The original requirement, design and
product baselines remain unchanged.

This record was added after release
publication for configuration status
accounting purposes.
