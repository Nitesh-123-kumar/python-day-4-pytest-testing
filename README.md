
# Python Unit Testing Suite

## Project Overview
This project demonstrates unit testing in Python using pytest.
It tests a calculator application with different operations,
input validation, and edge cases.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- Input validation
- Exception handling
- Automated testing
- Code coverage reporting

## Technologies Used
- Python
- pytest
- pytest-cov

## Project Structure
- app/: Contains calculator application.
- tests/: Contains automated test cases.
- reports/: Contains HTML coverage report.

## Design Choices
1. The application is divided into separate functions for better readability.
2. A common validation function avoids repeating input-checking logic.
3. pytest is used for simple and reliable automated testing.
4. Parametrized tests check multiple invalid inputs efficiently.
5. Edge cases are tested to improve application reliability.
6. pytest-cov measures code coverage and generates an HTML report.

## Installation

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd day-4-task-1-pytest-testing

python -m venv venv
```

Activate the environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest
```

## Generate Coverage Report

```bash
python -m pytest --cov=app --cov-report=term-missing --cov-report=html:reports/coverage
```

Open reports/coverage/index.html in your browser.

## Learning Outcomes
- Understanding pytest
- Writing unit test cases
- Testing edge cases
- Handling exceptions
- Measuring code coverage
