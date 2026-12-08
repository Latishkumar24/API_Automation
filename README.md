# Booking API Automation Framework

A reusable API automation project using Python, Requests and Pytest against the live public Restful Booker demo API.

## System under test
- Base URL: https://restful-booker.herokuapp.com
- API docs: https://restful-booker.herokuapp.com/apidoc/index.html
- Domain: hotel booking management
- Features: authentication, create, read, update, partial update, delete

This is a shared training/demo service, not a production hotel system. It can be reset or temporarily unavailable. Never use real customer or confidential data.

## Project structure
```text
booking_api_automation/
├── config/settings.py
├── src/api_client.py
├── src/booking_service.py
├── src/test_data.py
├── tests/conftest.py
├── tests/test_health.py
├── tests/test_auth.py
├── tests/test_booking_read.py
├── tests/test_booking_create.py
├── tests/test_booking_update.py
├── tests/test_booking_delete.py
├── .env.example
├── .gitignore
├── pytest.ini
└── requirements.txt
```

## Setup on Windows
```powershell
py -m venv venv
.\venv\Scripts\activate
python -m pip install -r requirements.txt
copy .env.example .env
pytest -v
```

## Run selected tests
```powershell
pytest -m smoke -v
pytest -m auth -v
pytest -m regression -v
pytest -m negative -v
pytest tests/test_booking_create.py -v
```

## HTML report
```powershell
pytest --html=reports/api_test_report.html --self-contained-html
```

## Framework design
- `config`: environment-specific settings; no hard-coded URL in test cases.
- `api_client`: reusable HTTP layer using `requests.Session`.
- `booking_service`: business-level API methods.
- `test_data`: unique dynamic test data.
- `conftest`: shared fixtures, authentication and test-data cleanup.
- `tests`: independent test scenarios grouped by feature.

## Coverage
Health check; valid and invalid authentication; list bookings; retrieve valid and invalid IDs; create booking; empty payload behavior; full update; partial update; invalid token; delete and verify deletion.

## Important execution notes
- The public API is shared by many learners; avoid parallel execution and excessive requests.
- The API may reset data or be temporarily unavailable.
- The demo API commonly returns 200 for create/update, 201 for ping and delete. Confirm actual behavior in its documentation and response before changing assertions.
- Invalid payload behavior may expose server-side validation gaps. The empty-payload test accepts 400 or 500 to document the current demo API behavior, not to claim that 500 is ideal.
- Test cleanup is best-effort; a shared demo service can fail between setup and teardown.

## Interview explanation
"I built a reusable API automation framework using Python Requests and Pytest. I separated HTTP communication into an API client, business endpoints into a service layer, configuration into environment settings, and scenarios into independent test modules. I used fixtures for authentication and test-data setup/cleanup, assertions for status codes and response payloads, markers for test selection, and an HTML report for execution visibility."

## Suggested next steps for a company project
Add JSON Schema contract validation, CI with Jenkins/GitHub Actions, secret management through CI variables, Allure reporting, and a dedicated isolated test environment. Do not run destructive tests against a real production customer system.
