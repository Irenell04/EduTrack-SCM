# EduTrack Test Cases

## Document Information

- CI ID: CI-011
- Version: 1.1.0
- Responsible Role: QA Lead
- Testing Environment: Controlled Library
- Status: Executed
- Related Change Requests: CR-001, CR-002

## Test Objective

To verify that the updated EduTrack implementation
meets the functional requirements FR001–FR006,
including the PDF export functionality introduced
through CR-002.

Regression testing is conducted to ensure that
the new functionality does not negatively affect
existing system functionalities.

## Test Results

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC001 | FR001 | Login with valid credentials | Login successful | Passed |
| TC002 | FR001 | Login with invalid password | Access denied | Passed |
| TC003 | FR002 | Execute logout function | Logout successful | Passed |
| TC004 | FR003 | Create portfolio with valid data | Portfolio created successfully | Passed |
| TC005 | FR003 | Create portfolio with empty title | Validation message displayed | Passed |
| TC006 | FR003 | Update own portfolio | Portfolio updated successfully | Passed |
| TC007 | FR003 | Update another student's portfolio | Access denied | Passed |
| TC008 | FR004 | Create assessment with valid data | Assessment created successfully | Passed |
| TC009 | FR004 | Update own assessment | Assessment updated successfully | Passed |
| TC010 | FR004 | Update another lecturer's assessment | Access denied | Passed |
| TC011 | FR005 | View existing student results | Matching results returned | Passed |
| TC012 | FR005 | View results for unknown student ID | No results found | Passed |
| TC013 | FR001 | Login with valid credentials | Login successful| Passed |
| TC014 | FR001 | Login with incorrect uppercase password | Invalid email or password| Passed |
| TC015 | FR006 | Export own academic results | PDF generated successfully with correct student results | Passed |
| TC016 | FR006 | Export another student's academic results | Access denied | Passed |
| TC017 | FR006 | Simulated unauthenticated user requests PDF export | Access denied | Passed |
| TC018 | FR006 | Lecturer requests PDF export | Access denied | Passed |
| TC019 | FR006 | Export without existing academic results | No results found | Passed |

## Regression Testing Summary - CR-001

- Change Request: CR-001
- CI Version: 1.0.1
- Total Test Cases: 14
- Passed: 14
- Failed: 0
- Pass Rate: 100%
- Testing Tool: GitHub Actions and Phyton unittest
- Workflow Run: #12
- Testing Date: 11 December 2026
- Tested By: Afiq Alias

The simulated authentication defect was detected in workflow #10 and corrected in workflow #11.
Additional authentication regression tests were executed successfully in workflow #12.

**QA Status:** Passed - Recommended for integration.

## Regression Testing Summary — CR-002

- Change Request: CR-002
- CI Version: 1.1.0
- Total Test Cases: 19
- Existing Regression Test Cases: 14
- New PDF Export Test Cases: 5
- Passed: 19
- Failed: 0
- Pass Rate: 100%
- Testing Tool: GitHub Actions and Python unittest
- Workflow Run: #16
- Pull Request: #10
- Testing Date: 16 December 2026
- Tested By: Afiq Alias

All 19 automated test cases were executed successfully.
The five new PDF export test cases passed, and no
regression failures were detected in the existing
14 test cases.

**QA Status:** Passed - Recommended for integration
within the tested simulation scope.

## Automated Testing Evidence - Product Baseline

- Tool: GitHub Actions
- Workflow: EduTrack CI Pipeline
- Workflow Run: #1
- Branch: develop
- Commit: 811b887
- Execution Duration: 9 seconds
- Pipeline Status: Success

## Automated Testing Evidence — CR-002

- Tool: GitHub Actions
- Workflow: EduTrack CI Pipeline
- Source Branch: feature/CR-002-pdf-export
- Target Branch: develop
- Pull Request: #10
- Workflow Run: #16
- Commit: 7bbd501
- Job Duration: 6 seconds
- Test Execution Time: 0.001 seconds
- Pipeline Status: Success
- Total Test Cases: 19
- Passed: 19
- Failed: 0
- Pass Rate: 100%
- Testing Date: 16 December 2026

All automated regression tests and new PDF export
tests were executed successfully.

One workflow warning was reported, but it did not
cause any automated test failures.

## Testing Limitations

The current implementation is a simplified SCM
simulation using temporary data.

The following limitations apply:

- Full database integration has not been verified.
- Actual user authentication and session management
  are not implemented.
- PDF export authorization is tested using simulated
  user roles and student IDs.
- PDF testing covers the document signature and
  expected academic results content.
- Browser download, PDF rendering and multi-page
  PDF generation have not been verified.
- Non-functional requirements, including system
  performance, have not been fully verified.

## Approval

### Product Baseline Approval

- Tested by: QA Lead
- Test Date: 11 December 2026
- QA Status: Approved for Product Baseline
  within the tested simulation scope.

### CR-002 Approval

- Related Change Request: CR-002
- Tested by: Afiq Alias (QA Lead)
- Test Date: 16 December 2026
- Workflow Run: #16
- Total Test Cases: 19
- Passed: 19
- Failed: 0
- QA Status: Passed
- Integration Recommendation: Recommended for integration
  within the tested simulation scope.
