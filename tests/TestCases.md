# EduTrack Test Cases

## Document Information

- CI ID: CI-011
- Version: 1.0.0
- Responsible Role: QA Lead
- Testing Environment: Controlled Library
- Status: Pending Execution

## Test Objective

To verify that the initial EduTrack implementation
meets the approved functional requirements before
establishing the Product Baseline.

## Test Cases

| Test ID | Requirement | Test Scenario | Expected Result | Status |
|---|---|---|---|---|
| TC001 | FR001 | Login with valid credentials | Login successful | Not Run |
| TC002 | FR001 | Login with invalid password | Access denied | Not Run |
| TC003 | FR002 | Execute logout function | Logout successful | Not Run |
| TC004 | FR003 | Create portfolio with valid data | Portfolio created successfully | Not Run |
| TC005 | FR003 | Create portfolio with empty title | Validation message displayed | Not Run |
| TC006 | FR003 | Update own portfolio | Portfolio updated successfully | Not Run |
| TC007 | FR003 | Update another student's portfolio | Access denied | Not Run |
| TC008 | FR004 | Create assessment with valid data | Assessment created successfully | Not Run |
| TC009 | FR004 | Update own assessment | Assessment updated successfully | Not Run |
| TC010 | FR004 | Update another lecturer's assessment | Access denied | Not Run |
| TC011 | FR005 | View existing student results | Matching results returned | Not Run |
| TC012 | FR005 | View results for unknown student ID | No results found | Not Run |

## Test Summary

- Total Test Cases: 12
- Passed: 0
- Failed: 0
- Not Executed: 12

## Testing Limitations

The current implementation is a simplified SCM
simulation using temporary data. Full database
integration, session management and non-functional
requirements require further verification.

## Approval

- Tested by: Pending
- Test Date: Pending
- QA Status: Pending
