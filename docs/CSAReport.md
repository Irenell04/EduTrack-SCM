# EduTrack Configuration Status Accounting (CSA) Report

## 1.0 Document Information

| Item | Description |
|---|---|
| CI ID | CI-018 |
| Project Name | EduTrack Student Portfolio and Assessment Management System |
| Document Name | Configuration Status Accounting Report |
| Version | 1.1.0 |
| Prepared By | Configuration Manager |
| Coordinated By | Project Manager |
| Report Date | 16 December 2026 |
| Previous Product Baseline | v1.0.0-prod |
| Target Release | v1.1.0 |
| Document Status | Reviewed - Pending Management Approval |

## 2.0 Introduction and Purpose

The Configuration Status Accounting (CSA)
Report provides a consolidated record of
the configuration management activities
performed for the EduTrack system.

This report documents the current status
of configuration items, established
baselines, change requests, implementation
activities and verification results.

### 2.1 Objectives

- Maintain accurate configuration item records.
- Track the status of all change requests.
- Ensure traceability between requirements,
  design, source code and test cases.
- Record automated CI/CD pipeline results.
- Maintain accountability for approved
  and rejected changes.
- Support the preparation of release v1.1.0.

### 2.2 Scope

This report covers configuration management
activities from the establishment of the
initial requirement baseline through the
implementation and verification of approved
change requests for the proposed v1.1.0 release.

The reported verification results apply to
the EduTrack prototype developed for the
SCM assignment.

## 3.0 Configuration Item Status

The configuration items are identified using
unique CI identifiers, version numbers,
file paths and assigned responsible roles.

The following table presents the current
configuration status for the proposed
release v1.1.0.

### 3.1 Configuration Item Register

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
| CI-012 | Release Notes | releases/ReleaseNotes.md | 1.1.0 | Configuration Manager | Pending Approval |
| CI-013 | Academic Results Module | src/results.py | 1.1.0 | Lead Developer | Verified |
| CI-014 | Automated Test Script | tests/test_edutrack.py | 1.1.0 | QA Lead | Verified |
| CI-015 | GitHub Actions CI Pipeline | .github/workflows/ci.yml | 1.0.0 | QA Lead | Baselined |
| CI-016 | Change Status Tracking Log | docs/ChangeLog.md | 1.0.0 | Project Manager | Created |
| CI-017 | Requirements Traceability Matrix | docs/RTM.md | 1.0.0 | Configuration Manager | Created |
| CI-018 | CSA Report | docs/CSAReport.md | 1.1.0 | Configuration Manager | Draft |

### 3.2 Configuration Item Status Summary

| Status | Total |
|---|---|
| Baselined | 5 |
| Verified | 9 |
| Created | 2 |
| Draft | 1 |
| Pending Approval | 1 |
| Total Configuration Items | 18 |

### 3.3 Configuration Control

All configuration items are maintained in
the centralized GitHub repository.

Approved changes are tracked through
GitHub Issues, dedicated branches,
pull requests and commit histories.

The original baselines remain unchanged.

New and modified configuration items
are prepared for inclusion in the
proposed release v1.1.0.

## 4.0 Baseline Status

Formal baselines were established throughout
the EduTrack project to maintain configuration
integrity and prevent unauthorized changes.

Each baseline is identified using a unique
GitHub version tag.

### 4.1 Baseline Register

| Baseline | Version Tag | Configuration Items | Status |
|---|---|---|---|
| Requirement Baseline | v1.0.0-req | Approved SRS, functional and non-functional requirements | Established |
| Design Baseline | v1.0.0-des | Architecture Diagram, ERD, Use Case Diagram and SDD | Established |
| Product Baseline | v1.0.0-prod | Source code, database script, configuration file, test results and release notes | Established |
| Updated Product Release | v1.1.0 | Approved changes, updated documentation and regression testing results | Pending Release |

### 4.2 Baseline Protection

The main branch serves as the Static Library
and is protected against uncontrolled changes.

Approved modifications are implemented in
dedicated feature or hotfix branches before
integration into the develop branch.

Changes undergo impact analysis, approval,
peer review and automated testing before
release integration.

### 4.3 Baseline Integrity

The original requirement, design and product
baseline tags remain unchanged.

CR-001, CR-002 and CR-003 were processed
through formal change control procedures.

CR-004 was rejected and did not introduce
any implementation changes.

The approved changes are prepared for
inclusion in release v1.1.0.

## 5.0 Change Request Status

Four change requests were submitted and
processed through the formal change
management procedure.

Each request underwent impact analysis
and evaluation by the appropriate
approval authority before a final
decision was made.

### 5.1 Change Request Register

| CR ID | Description | Change Type | Approval Authority | Decision | Final Status |
|---|---|---|---|---|---|
| CR-001 | Fix Login Authentication Bug | Corrective | CCB | Approved | Closed |
| CR-002 | Add PDF Export Feature | Enhancement | CCB | Approved | Closed |
| CR-003 | Optimize Database Query Performance | Performance Improvement | Project Manager | Approved | Closed |
| CR-004 | Allow Public Access to Student Academic Results | Enhancement | CCB | Rejected | Rejected and Closed |

### 5.2 Change Request Statistics

| Metric | Total |
|---|---|
| Submitted | 4 |
| Evaluated | 4 |
| Approved | 3 |
| Rejected | 1 |
| Implemented | 3 |
| Verified | 3 |
| Closed | 4 |
| Outstanding | 0 |
| Approval Rate | 75% |
| Rejection Rate | 25% |
| Closure Rate | 100% |

### 5.3 Implementation and Verification Evidence

| CR ID | Implementation Branch | Pull Request | Verification Evidence |
|---|---|---|---|
| CR-001 | hotfix/CR-001-login | PR #8 | Workflow #12 - 14/14 Passed |
| CR-002 | feature/CR-002-pdf-export | PR #10 | Workflow #16 - 19/19 Passed |
| CR-003 | feature/CR-003-db-optimization | PR #12 | Workflow #18 - 15/15 Passed |
| CR-004 | Not applicable | Not applicable | CCB Rejection Decision |

### 5.4 Final Integration Verification

Following the integration of CR-002 and
CR-003, the combined regression testing
was successfully executed on the
develop branch.

- Workflow Run: #26
- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Pass Rate: 100%

### 5.5 Rejected Change Request

CR-004 was rejected by the Configuration
Control Board due to significant security
and privacy risks and low expected
business value.

No implementation activities or configuration
item version changes were performed.

The rejected request remains recorded
in GitHub Issues, the CI Register and
the Change Status Tracking Log for
future audit purposes.

### 5.6 Change Management Summary

All four change requests have been
formally processed and closed.

The three approved requests have been
implemented and verified within the
tested prototype scope.

CR-001 involved reproducing a simulated
authentication defect and restoring the
original correct password verification
logic, with additional regression tests.

The original Product Baseline remains
unchanged.

## 6.0 Requirements Traceability Matrix

The Requirements Traceability Matrix (RTM)
establishes relationships between software
requirements, system design, source code,
test cases and change requests.

It ensures that approved changes can be
traced throughout the software development
and configuration management processes.

### 6.1 Functional Requirements Traceability

| Requirement ID | Requirement | Design Component | Source Code | Test Cases | Related CR | Status |
|---|---|---|---|---|---|---|
| FR001 | User Authentication | Authentication Module | src/login.py | TC001, TC002, TC013, TC014 | CR-001 | Passed |
| FR002 | User Logout | Authentication Module | src/login.py | TC003 | None | Passed |
| FR003 | Portfolio Management | Portfolio Management Module | src/portfolio.py | TC004-TC007 | None | Passed |
| FR004 | Assessment Management | Assessment Management Module | src/assessment.py | TC008-TC010 | None | Passed |
| FR005 | View Academic Results | Results Management Module | src/results.py | TC011, TC012 | None | Passed |
| FR006 | Export Academic Results PDF | Results Management Module, UC008 | src/results.py | TC015-TC019 | CR-002 | Passed |

### 6.2 Non-Functional Requirements Traceability

| Requirement ID | Requirement | Design Component | Implementation | Verification | Related CR | Status |
|---|---|---|---|---|---|---|
| NFR001 | Response Time | Database and Performance Design | database/database.sql | TC020 | CR-003 | Partially Verified |
| NFR002 | Credential Protection | Authentication and Security Design | src/login.py | Code Review | None | Partially Verified |
| NFR003 | User-Friendly Interface | User Interface Design | Not implemented | Not tested | None | Not Verified |
| NFR004 | Role-Based Access Control | Security and Authorization Design | src/portfolio.py, src/assessment.py, src/results.py | TC007, TC010, TC016-TC018 | CR-002 | Partially Verified |

### 6.3 Rejected Change Request Traceability

| CR ID | Potentially Affected Requirements | Decision | Implementation Status |
|---|---|---|---|
| CR-004 | FR001, FR005, NFR004 | Rejected | Not implemented |

### 6.4 Traceability Summary

| Metric | Result |
|---|---|
| Total Functional Requirements | 6 |
| Functional Requirements Mapped to Tests | 6 |
| Functional Requirement Test Coverage | 100% |
| Total Non-Functional Requirements | 4 |
| Partially Verified Non-Functional Requirements | 3 |
| Unverified Non-Functional Requirements | 1 |
| Total Automated Test Cases | 20 |
| Passed Test Cases | 20 |
| Failed Test Cases | 0 |
| Automated Test Pass Rate | 100% |

### 6.5 Traceability Conclusion

All six functional requirements have been
mapped to automated test cases.

The approved change requests are traceable
to their affected requirements, design
components, source code and verification
activities.

However, the automated testing results do
not demonstrate complete production-level
system verification.

The detailed traceability records are
maintained in docs/RTM.md (CI-017).

## 7.0 Automated CI/CD Pipeline Evidence

GitHub Actions is used to automate software
testing and support continuous integration
throughout the EduTrack project.

The automated pipeline provides verification
evidence before and after the integration
of approved changes.

### 7.1 Pipeline Configuration

| Configuration | Description |
|---|---|
| Pipeline Name | EduTrack CI Pipeline |
| Configuration Item | CI-015 |
| Workflow File | .github/workflows/ci.yml |
| Testing Framework | Python unittest |
| Execution Environment | Ubuntu |
| Python Version | 3.11 |
| Responsible Role | QA Lead |
| Automated Job | automated-testing |

### 7.2 Pipeline Triggers

The automated pipeline is triggered by:

- Push events to the main branch.
- Push events to the develop branch.
- Pull requests targeting main or develop.
- Manual workflow execution.

### 7.3 Pipeline Execution Process

1. Checkout the source code.
2. Set up the Python environment.
3. Execute the automated test script.
4. Generate testing results.
5. Report the workflow execution status.

### 7.4 Historical Pipeline Evidence

| Workflow | Testing Activity | Result | Status |
|---|---|---|---|
| #1 | Initial Product Baseline Testing | 12/12 Passed | Successful |
| #10 | CR-001 Simulated Defect Reproduction | Authentication Test Failed | Failed |
| #12 | CR-001 Regression Testing | 14/14 Passed | Successful |
| #16 | CR-002 PDF Export Testing | 19/19 Passed | Successful |
| #18 | CR-003 Database Optimization Testing | 15/15 Passed | Successful |
| #24 | Combined Testing After Conflict Resolution | 20/20 Passed | Successful |
| #26 | Post-Integration Regression Testing | 20/20 Passed | Successful |

### 7.5 Post-Integration Testing Results

| Testing Metric | Result |
|---|---|
| Workflow Run | #26 |
| Branch | develop |
| Related Pull Request | #12 |
| Testing Date | 16 December 2026 |
| Total Test Cases | 20 |
| Passed | 20 |
| Failed | 0 |
| Pass Rate | 100% |
| Job Duration | 11 seconds |
| Test Execution Time | 0.010 seconds |
| Warnings | 1 |
| Workflow Status | Successful |

### 7.6 Pipeline Evaluation

The automated CI/CD pipeline supported
early defect detection, regression testing
and verification of integrated changes.

The failed workflow during CR-001
demonstrated the ability of automated
testing to detect the simulated
authentication defect.

Subsequent successful workflow executions
provided evidence that the approved changes
passed the defined automated test cases.

A warning was recorded in Workflow #26,
but it did not cause any test failures.

### 7.7 Supporting Evidence

Supporting screenshots of GitHub Actions
workflow executions and automated testing
logs are included in Part C of the
consolidated SCM Technical Report.

## 8.0 Merge Conflict Resolution

A merge conflict occurred during the
integration of CR-003 after CR-002
was merged into the develop branch.

Both change requests modified the same
testing configuration items independently.

### 8.1 Conflict Information

| Item | Description |
|---|---|
| Related Change Requests | CR-002 and CR-003 |
| Pull Request | #12 |
| Source Branch | feature/CR-003-db-optimization |
| Target Branch | develop |
| Conflict Resolution Date | 16 December 2026 |
| Responsible Role | Lead Developer |
| Resolution Tool | GitHub Web Conflict Editor |

### 8.2 Affected Configuration Items

| CI ID | File Path | Conflict Description |
|---|---|---|
| CI-011 | tests/TestCases.md | Conflicting document versions, test cases and verification records |
| CI-014 | tests/test_edutrack.py | Conflicting version information and additional automated test cases |

### 8.3 Conflict Resolution Procedure

1. Identified conflicting files in PR #12.
2. Opened the GitHub Web Conflict Editor.
3. Reviewed changes from both branches.
4. Retained approved changes from CR-002
   and CR-003.
5. Reconciled document and test script
   versions to 1.1.0.
6. Retained all 20 automated test cases.
7. Removed conflict markers.
8. Committed the resolved files.
9. Executed combined regression testing.
10. Obtained final peer review approval.
11. Merged the approved changes into develop.
12. Performed post-integration verification.

### 8.4 Verification Results

| Verification Activity | Evidence | Result |
|---|---|---|
| Combined Regression Testing | Workflow #24 | 20/20 Passed |
| Final Technical Peer Review | PR #12 | Approved |
| Integration into Controlled Library | PR #12 | Merged |
| Post-Integration Regression Testing | Workflow #26 | 20/20 Passed |

### 8.5 Conflict Resolution Outcome

The merge conflicts were successfully
resolved without losing the approved
changes from either change request.

All 20 automated test cases were retained
and passed following conflict resolution
and integration into the develop branch.

The original Product Baseline
v1.0.0-prod remained unchanged.

Supporting screenshots and commit history
are provided in Part B of the consolidated
SCM Technical Report.

## 9.0 Release Readiness and Limitations

The EduTrack prototype has undergone formal
change control, peer review, automated
regression testing and configuration
status accounting in preparation for
release v1.1.0.

### 9.1 Release Readiness Assessment

| Release Criteria | Status |
|---|---|
| Original Baselines Established | Completed |
| Approved Change Requests Implemented | Completed |
| Rejected Change Request Recorded | Completed |
| All Change Requests Closed | Completed |
| Merge Conflicts Resolved | Completed |
| Final Peer Review | Completed |
| Post-Integration QA Verification | Completed |
| Automated Regression Testing | 20/20 Passed |
| Change Status Tracking Log | Completed |
| Requirements Traceability Matrix | Completed |
| CI Register Synchronization | Completed |
| Updated Release Notes | Completed - Pending Approval |
| CSA Report Approval | Pending |
| Final Release Integration | Pending |
| Release Tag v1.1.0 | Pending |

### 9.2 Release Contents

The proposed release v1.1.0 includes:

- Authentication regression testing improvements.
- Academic results PDF export functionality.
- Database query optimization using indexing.
- Updated requirements and design documentation.
- Updated automated test cases and results.
- Change Status Tracking Log.
- Requirements Traceability Matrix.
- Configuration Status Accounting Report.

### 9.3 Known Limitations

| Area | Limitation |
|---|---|
| System Implementation | The system is a simplified prototype for demonstrating SCM practices. |
| Authentication | Production-level authentication and session management are not implemented. |
| Security | Full security and vulnerability testing has not been performed. |
| Performance | Database index usage is verified, but actual response-time improvement has not been measured. |
| PDF Export | PDF structure and content are tested, but browser download and visual rendering are not fully verified. |
| User Interface | Full graphical user interface and usability testing are not implemented. |
| CI/CD Pipeline | Automated integration testing is implemented, but automated deployment is not configured. |

### 9.4 Release Recommendation

Based on the successful automated regression
testing results and completed change control
activities, the EduTrack prototype is
recommended for release v1.1.0, subject to
final configuration updates, management
approval and release integration.

This recommendation applies to the SCM
assignment prototype and does not represent
approval for production deployment.

## 10.0 Conclusion and Approval

### 10.1 Conclusion

The Configuration Status Accounting process
provides a consolidated record of the
configuration management activities
performed throughout the EduTrack project.

The project established three formal
baselines and maintained controlled
configuration item versions through
a centralized GitHub repository.

Four change requests were formally evaluated,
with three approved and one rejected.

All approved change requests were implemented,
verified and formally closed. The rejected
change request was retained for audit
and traceability purposes.

Merge conflicts were successfully resolved,
and all 20 automated test cases passed
following integration into the develop branch.

The original Product Baseline v1.0.0-prod
remains unchanged.

The EduTrack prototype is recommended for
release v1.1.0, subject to final configuration
review and management approval.

### 10.2 Supporting Configuration Documents

| Document | File Path |
|---|---|
| Configuration Item Register | docs/CIRegister.md |
| Change Status Tracking Log | docs/ChangeLog.md |
| Requirements Traceability Matrix | docs/RTM.md |
| Test Cases and Results | tests/TestCases.md |
| Release Notes | releases/ReleaseNotes.md |
| Automated CI Pipeline | .github/workflows/ci.yml |

### 10.3 Report Approval

| Role | Responsibility | Status |
|---|---|---|
| Configuration Manager | Prepare and verify configuration records | Reviewed |
| Lead Developer | Confirm implementation and integration records | Reviewed |
| QA Lead | Confirm testing and verification evidence | Reviewed |
| System/Security Architect | Confirm technical and security evaluation | Reviewed |
| Project Manager | Final report and release approval | Pending Approval |

### 10.4 Final Approval Record

### 10.4 Final Approval Record

- Prepared By: Configuration Manager
- Reviewed By: Configuration Manager, Lead Developer,
  QA Lead and System/Security Architect
- Review Date: 16 December 2026
- Approved By: Pending
- Approval Date: Pending
- Document Version: 1.1.0
- Document Status: Reviewed - Pending Management Approval
- Target Release: v1.1.0
