# EduTrack Test Cases

## Document Information

- CI ID: CI-011
- Version: 1.0.1
- Responsible Role: QA Lead
- Testing Environment: Controlled Library
- Status: Executed

## Test Objective

To verify that the initial EduTrack implementation
meets the approved functional requirements before
establishing the Product Baseline.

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

## Regression Testing Summary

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

## Automated Testing Evidence

- Tool: GitHub Actions
- Workflow: EduTrack CI Pipeline
- Workflow Run: #1
- Branch: develop
- Commit: 811b887
- Execution Duration: 9 seconds
- Pipeline Status: Success

## Testing Limitations

The current implementation is a simplified SCM
simulation using temporary data. Full database
integration, session management and non-functional
requirements have not been verified.

## Approval

- Tested by: QA Lead
- Test Date: 11 December 2026
- QA Status: Approved for Product Baseline
  within the tested simulation scope.
