# QA Automation Task — Playwright (Python)

## Overview

This repository contains UI automation tests and documentation for a mock QA web application:

https://qa-test-web-app.vercel.app/index.html

The goal of this project was to:

- Design structured test cases
- Identify and document defects
- Automate critical user flows
- Demonstrate maintainable test architecture using Page Object Model

The application intentionally contains defects as part of the QA evaluation.

---

## Tech Stack

- Python 3.x
- Playwright (sync API)
- Pytest
- Page Object Model (POM)

---

## Project Structure
pages/
├── base_page.py
└── register_page.py

tests/
├── test_registration.py
└── test_login.py

utils/
└── test_data.py

pytest.ini
requirements.txt
TEST_REPORT.md


---

## Test Coverage

### Registration

- REG-001 — Submit empty form
- REG-003 — Invalid email format validation
- REG-005 — Password minimum length validation
- REG-006 — Password mismatch validation
- REG-009 — Successful registration
- REG-011 — Duplicate email prevention

### Login

- LOG-001 — Successful login
- LOG-002 — Failed login (wrong password)

Both positive and negative scenarios are covered.

---

## Setup (Windows PowerShell Example)

Create virtual environment:


python -m venv venv
venv\Scripts\Activate.ps1


Install dependencies:


pip install -r requirements.txt
playwright install


---

## Running Tests

Run all tests:


python -m pytest -s


Run only registration tests:


python -m pytest tests/test_registration.py -s


Run only login tests:


python -m pytest tests/test_login.py -s


Run a specific test:


python -m pytest -k reg_006 -s


---

## Notes

- Some tests are expected to fail because they validate known defects in the application.
- The browser runs in headed mode for visibility.
- The automation suite is structured for maintainability and future regression expansion.

---

## Author

Mario Tonković