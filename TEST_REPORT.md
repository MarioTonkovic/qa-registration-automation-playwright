# Test Report — QA Test Web Application

Application under test:  
https://qa-test-web-app.vercel.app/index.html

Scope: Registration and Login flows  
Automation Tooling: Playwright (Python) + Pytest  
Architecture: Page Object Model (POM)

---

# 1. Test Objectives

- Validate Registration workflow
- Validate Login workflow
- Detect validation, UX, and functional defects
- Provide regression-ready automation coverage

---

# 2. In Scope

- Field validation
- Form submission behavior
- Password validation logic
- Duplicate email prevention
- Login authentication flow
- UI feedback behavior (Web & Mobile)

---

# 3. Out of Scope

- Backend/API validation
- Database validation
- Performance testing
- Advanced security testing

---

# 4. Automated Test Coverage

## Registration Tests

- REG-001 — Empty form submission
- REG-003 — Invalid email formats (parametrized)
- REG-005 — Password minimum length
- REG-006 — Password mismatch
- REG-009 — Successful registration
- REG-011 — Duplicate email prevention

## Login Tests

- LOG-001 — Successful login
- LOG-002 — Failed login (wrong password)

---

# 5. Defect Summary

| Bug ID | Description |
|--------|------------|
| BUG-001 | Email field accepts invalid email formats |
| BUG-002 | Registration succeeds even when Password and Confirm Password do not match |
| BUG-003 | Form allows submission without accepting terms |
| BUG-004 | Email uniqueness validation is case-sensitive |
| BUG-005 | Security Question logic inconsistent and not conditionally validated |
| BUG-006 | "Select a question" treated as valid dropdown value |
| BUG-007 | Remember Me functionality not implemented (no session persistence) |
| BUG-008 | Rapid multi-click on Login triggers multiple authentication requests |
| BUG-009 | Mobile: Email validation error not visible |
| BUG-010 | Mobile: Password minimum length error not visible |
| BUG-011 | Mobile: Security Question field not visible in Forgot Password |
| BUG-012 | Mobile: Remember Me checkbox not visible |

---

# 6. Final Automation Execution Results

Command executed:
python -m pytest -s


Execution summary:

- Total tests executed: 14
- Passed: 9
- Failed: 5
- Execution time: ~75 seconds

---

## Failed Tests

### REG-003 — Invalid Email Validation

Failed scenarios:

- user@domain
- user@@domain.com
- user@domain@domain.com
- user@@@domain.com

Expected:
Invalid email formats should be rejected.

Actual:
Application accepts certain invalid formats and does not display validation error.

Related defect:
BUG-001

---

### REG-006 — Password Mismatch

Expected:
Registration should fail when passwords do not match.

Actual:
Application redirects to:

index.html?registered=true

Registration succeeds despite mismatch.

Related defect:
BUG-002

---

# 7. Conclusion

The automation suite successfully detects critical validation defects within the Registration workflow.

Failing tests confirm documented defects and demonstrate that the automation framework correctly validates expected business logic.

The test architecture follows Page Object Model principles and is structured for scalability and regression use.

