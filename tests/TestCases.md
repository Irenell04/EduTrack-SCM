# EduTrack Test Cases

## Document Information

- CI ID: CI-011
- Version: 1.0.2
- Responsible Role: QA Lead
- Testing Environment: Controlled Library
- Status: Executed
- Related Change Requests: CR-001, CR-003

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
| TC020 | CR-003 | Verify database query optimization | Execute the database script and compare query execution plans with and without the index. | Query uses the index when available and performs a table scan without it. | Passed |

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

## Regression Testing Summary — CR-003

| Item | Result |
|---|---|
| Related Change Request | CR-003 |
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass Rate | 100% |
| Testing Method | Automated Regression Testing |
| Testing Tool | GitHub Actions and Python unittest |
| Workflow Run | #18 |
| Testing Date | 16 December 2026 |
| Tested By | QA Lead |
| Overall Status | Passed |

## Database Optimization Verification — CR-003

| Verification Item | Expected Result | Actual Result |
|---|---|---|
| Database Script Execution | Successful execution | Passed |
| Database Index Creation | Index created successfully | Passed |
| Query Plan Without Index | Full table scan | Passed - SCAN results |
| Query Plan With Index | Uses idx_results_assessment_id | Passed - Index used |
| Regression Testing | All 15 test cases pass | Passed - 15/15 |

## Verification Conclusion

The automated test TC020 successfully verified that
the database query uses the newly created index.

Without the index, the query performs a table scan.

All 15 automated test cases passed successfully
in GitHub Actions Workflow Run #18.

Actual database response-time improvement has not
been measured.

## Automated Testing Evidence

- Tool: GitHub Actions
- Workflow: EduTrack CI Pipeline
- Workflow Run: #1
- Branch: develop
- Commit: 811b887
- Execution Duration: 9 seconds
- Pipeline Status: Success

## Automated Testing Evidence — CR-003

- Testing Platform: GitHub Actions
- Workflow Name: EduTrack CI Pipeline
- Workflow Run: #18
- Execution Date: 16 December 2026
- Total Test Cases: 15
- Passed: 15
- Failed: 0
- Pass Rate: 100%
- Job Duration: 5 seconds
- Test Execution Time: 0.038 seconds
- Workflow Status: Successful
- Annotations: 1 warning (Node.js 20 deprecation)
- Warning Impact: No observed impact on test execution. 
- Evidence: GitHub Actions Workflow Run #18

The automated testing pipeline successfully executed
all 15 test cases, including TC020 for database
index verification.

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

## QA Approval — CR-003

- Tested By: Pending
- Role: QA Lead
- Testing Date: Pending
- Test Result: Pending
- QA Recommendation: Pending
- Approval Status: Pending
