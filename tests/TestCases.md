
# EduTrack Test Cases

## Document Information

- CI ID: CI-011
- Version: 1.1.0
- Responsible Role: QA Lead
- Testing Environment: Controlled Library
- Status: Verified - Post-Integration Testing Passed
- Related Change Requests: CR-001, CR-002, CR-003

## Test Objective

To verify that the updated EduTrack implementation
meets the functional requirements FR001–FR006,
including the PDF export functionality introduced
through CR-002 and the database query optimization
introduced through CR-003.

Regression testing is conducted to ensure that
the approved changes do not negatively affect
existing system functionalities.

## Test Results

The following results represent testing completed
before the integration of CR-002 and CR-003.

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
| TC013 | FR001 | Login with valid lecturer credentials | Login successful | Passed |
| TC014 | FR001 | Login with incorrect uppercase password | Invalid email or password | Passed |
| TC015 | FR006 | Export own academic results | PDF generated successfully with correct student results | Passed |
| TC016 | FR006 | Export another student's academic results | Access denied | Passed |
| TC017 | FR006 | Simulated unauthenticated user requests PDF export | Access denied | Passed |
| TC018 | FR006 | Lecturer requests PDF export | Access denied | Passed |
| TC019 | FR006 | Export without existing academic results | No results found | Passed |
| TC020 | CR-003 | Verify database query optimization | Query uses the index when available and performs a table scan without it | Passed |

## Regression Testing Summary — CR-001

- Change Request: CR-001
- CI Version: 1.0.1
- Total Test Cases: 14
- Passed: 14
- Failed: 0
- Pass Rate: 100%
- Testing Tool: GitHub Actions and Python unittest
- Workflow Run: #12
- Testing Date: 11 December 2026
- Tested By: Afiq Alias

The simulated authentication defect was detected in
workflow #10 and corrected in workflow #11.

Additional authentication regression tests were
executed successfully in workflow #12.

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

## Regression Testing Summary — CR-003

| Item | Result |
|---|---|
| Related Change Request | CR-003 |
| CI Version | 1.0.2 (Provisional) |
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Pass Rate | 100% |
| Testing Method | Automated Regression Testing |
| Testing Tool | GitHub Actions and Python unittest |
| Workflow Run | #18 |
| Pull Request | #12 |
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

### Verification Conclusion

The automated test TC020 successfully verified that
the database query uses the newly created index.

Without the index, the query performs a table scan.

All 15 automated test cases passed successfully
in GitHub Actions Workflow Run #18.

Actual database response-time improvement has not
been measured.

## Combined Integration Testing Summary

| Item | Result |
|---|---|
| Related Change Requests | CR-001, CR-002, CR-003 |
| CI Version | 1.1.0 |
| Total Test Cases | 20 |
| Original Baseline Test Cases | 12 |
| CR-001 Test Cases | 2 |
| CR-002 Test Cases | 5 |
| CR-003 Test Cases | 1 |
| Passed | 20 |
| Failed | 0 |
| Pass Rate | 100% |
| Workflow Run | #24 |
| Pull Request | #12 |
| Testing Date | 16 December 2026 |
| Overall Status | Passed |

All 20 automated test cases passed successfully
following the merge conflict resolution.

No regression failures were detected within
the tested prototype scope.

Both CR-002 and CR-003 modifications were
successfully retained.

## Automated Testing Evidence — Product Baseline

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

## Automated Testing Evidence — CR-003

- Testing Platform: GitHub Actions
- Workflow Name: EduTrack CI Pipeline
- Source Branch: feature/CR-003-db-optimization
- Target Branch: develop
- Pull Request: #12
- Workflow Run: #18
- Execution Date: 16 December 2026
- Total Test Cases: 15
- Passed: 15
- Failed: 0
- Pass Rate: 100%
- Total Workflow Duration: 10 seconds
- Job Duration: 5 seconds
- Test Execution Time: 0.038 seconds
- Workflow Status: Successful
- Annotations: 1 warning (Node.js 20 deprecation)
- Warning Impact: No observed impact on test execution.
- Evidence: GitHub Actions Workflow Run #18

The automated testing pipeline successfully executed
all 15 test cases, including TC020 for database
index verification.

## Automated Testing Evidence — Combined Integration

- Testing Platform: GitHub Actions
- Workflow Name: EduTrack CI Pipeline
- Source Branch: feature/CR-003-db-optimization
- Target Branch: develop
- Pull Request: #12
- Workflow Run: #24
- Execution Date: 16 December 2026
- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Pass Rate: 100%
- Job Duration: 5 seconds
- Test Execution Time: 0.004 seconds
- Workflow Status: Successful
- Annotations: 1 warning (Node.js 20 deprecation
- Warning Impact: No observed impact on test execution.
- Evidence: GitHub Actions Workflow Run #24

The automated testing pipeline successfully executed
all 20 test cases following merge conflict resolution.

The results confirm that the automated test cases
for CR-001, CR-002 and CR-003 were retained.

No regression failures were detected within
the tested prototype scope.

## Merge Conflict Resolution

- Related Change Requests: CR-002 and CR-003
- Pull Request: #12
- Resolved By: Lead Developer
- Resolution Date: 16 December 2026
- Resolution Method: Manual Merge Conflict Resolution
- Tool: GitHub Web Conflict Editor

### Conflicting Configuration Items

| CI ID | File | Conflict |
|---|---|---|
| CI-011 | tests/TestCases.md | Document version, test cases and testing evidence |
| CI-014 | tests/test_edutrack.py | Version information and automated test cases |

### Resolution Actions

- Reconciled both CI versions to 1.1.0.
- Retained all related Change Request references.
- Preserved PDF export test cases TC015-TC019.
- Preserved database optimization test case TC020.
- Retained historical testing evidence.
- Removed all merge conflict markers.
- Committed the resolved files to the feature branch.

### Verification Results

- Workflow Run: #24
- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Pass Rate: 100%
- Conflict Resolution Status: Successfully Resolved

The combined regression testing confirmed that
both sets of modifications were retained without
any detected regression failures.

Final verification on the develop branch remains
pending until Pull Request #12 is merged.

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
- Database optimization testing verifies index usage
  through SQLite query execution plans.
- Actual database response-time improvement has not
  been measured.
- Non-functional requirements, including system
  performance, have not been fully verified.

## Post-Integration Regression Testing

- Related Change Requests: CR-001, CR-002, CR-003
- Testing Date: 16 December 2026
- Branch: develop
- Pull Request: #12
- Workflow Run: #26
- Testing Method: Automated Regression Testing

| Testing Metric | Result |
|---|---|
| Total Test Cases | 20 |
| Passed | 20 |
| Failed | 0 |
| Pass Rate | 100% |
| Job Duration | 11 seconds |
| Test Execution Time | 0.010 seconds |
| Warnings | 1 |
| Workflow Status | Successful |

### Verification Conclusion

All 20 automated test cases passed successfully
after the integration of CR-002 and CR-003 into
the develop branch.

No regression failures were detected within
the tested prototype scope.

The integrated changes are recommended for
inclusion in release v1.1.0.

## Approval

### Product Baseline Approval

- Tested By: QA Lead
- Test Date: 11 December 2026
- QA Status: Approved for Product Baseline
  within the tested simulation scope.

### CR-002 Approval

- Related Change Request: CR-002
- Tested By: Afiq Alias (QA Lead)
- Test Date: 16 December 2026
- Workflow Run: #16
- Total Test Cases: 19
- Passed: 19
- Failed: 0
- QA Status: Passed
- Integration Recommendation: Recommended for integration
  within the tested simulation scope.

### CR-003 Approval

- Related Change Request: CR-003
- Tested By: QA Lead
- Test Date: 16 December 2026
- Workflow Run: #18
- Total Test Cases: 15
- Passed: 15
- Failed: 0
- QA Status: Testing Passed
- Integration Recommendation: Subject to QA Lead confirmation
  and successful combined regression testing.

### Combined Integration Approval

- Related Change Requests: CR-001, CR-002, CR-003
- Tested By: Afiq Alias
- Role: QA Lead
- Testing Date: 16 December 2026
- Workflow Run: #24
- Pull Request: #12
- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Pass Rate: 100%
- Test Result: Passed
- QA Recommendation: Recommended for Integration
- Approval Status: QA Verified (Pre-integration)

#### QA Conclusion

All 20 automated test cases passed successfully
following the merge conflict resolution.

The automated testing confirmed that the
authentication, PDF export and database
optimization test cases were retained.

No regression failures were detected within
the tested prototype scope.

The changes are recommended for integration
into the develop branch, subject to final
peer review.

Post-integration verification remains pending.

### Final Post-Integration QA Approval

- Related Change Requests: CR-001, CR-002, CR-003
- Verified By: Afiq Alias
- Role: QA Lead
- Verification Date: 16 December 2026
- Branch: develop
- Workflow Run: #26
- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Pass Rate: 100%
- Approval Status: Verified

#### Final QA Conclusion

All 20 automated test cases passed successfully
following the integration of CR-002 and CR-003.

The approved changes have been verified within
the tested prototype scope.

CR-002 and CR-003 are recommended for closure
after the Configuration Manager updates the
CI Register.

The integrated changes are recommended for
release v1.1.0.
