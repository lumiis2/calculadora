# 🧮 Calculator Pro

Calculator Pro is a simple calculator application built with Python and Streamlit. The project was developed as part of a GitHub Actions assignment to demonstrate automated testing across multiple operating systems and Python versions.

The application provides a user-friendly graphical interface for performing common mathematical operations while maintaining a tested backend and a complete Continuous Integration (CI) workflow.

---

## Features

### Mathematical Operations

* Addition
* Subtraction
* Multiplication
* Division
* Power
* Square Root

### User Interface

* Built with Streamlit
* Clean and intuitive layout
* Error handling with friendly messages
* Operation history tracking
* Responsive design

### Testing

* Unit tests implemented using Pytest
* Validation of mathematical operations
* Validation of error conditions

### Continuous Integration

* Automated testing with GitHub Actions
* Multi-platform execution
* Multi-version Python testing

---

## Project Structure

```text
Calculator-Pro/
│
├── app.py
├── calculator.py
├── requirements.txt
├── README.md
│
├── tests/
│   └── test_calculator.py
│
└── .github/
    └── workflows/
        └── tests.yml
```

### File Description

| File                          | Purpose                                               |
| ----------------------------- | ----------------------------------------------------- |
| `calculator.py`               | Contains all calculator operations and business logic |
| `app.py`                      | Streamlit user interface                              |
| `tests/test_calculator.py`    | Unit tests using Pytest                               |
| `requirements.txt`            | Project dependencies                                  |
| `README.md`                   | Project documentation                                 |
| `.github/workflows/tests.yml` | GitHub Actions workflow configuration                 |

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd Calculator-Pro
```

### 2. Create a virtual environment (optional)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

After execution, Streamlit will provide a local URL similar to:

```text
http://localhost:8501
```

Open the URL in your browser to use the calculator.

---

## Running the Tests

Execute all tests with:

```bash
pytest
```

Example output:

```text
==================
8 passed
==================
```

---

## GitHub Actions

The project uses GitHub Actions to automatically run tests whenever code is pushed to the repository or a pull request is opened.

### Trigger Events

* Push
* Pull Request

### Workflow Steps

1. Checkout repository
2. Configure Python version
3. Install dependencies
4. Run Pytest

### Matrix Strategy

The workflow executes tests across multiple operating systems and Python versions.

#### Operating Systems

* Ubuntu
* Windows
* macOS

#### Python Versions

* Python 3.11
* Python 3.12

This results in six independent test executions:

| Operating System | Python Version |
| ---------------- | -------------- |
| Ubuntu           | 3.11           |
| Ubuntu           | 3.12           |
| Windows          | 3.11           |
| Windows          | 3.12           |
| macOS            | 3.11           |
| macOS            | 3.12           |

---

## Supported Operating Systems

The application and automated tests support:

* Ubuntu
* Windows
* macOS

---

## Supported Python Versions

The project is tested on:

* Python 3.11
* Python 3.12

---

## Technologies Used

* Python
* Streamlit
* Pytest
* GitHub Actions

---

## Assignment Requirements Covered

* Small application implemented in Python
* More than five unit tests
* Automated testing with GitHub Actions
* Execution on Ubuntu, Windows, and macOS
* Execution on Python 3.11 and Python 3.12
* Continuous Integration workflow using matrix strategy

---

## Author

Calculator Pro was developed as an academic project to explore automated testing and Continuous Integration using GitHub Actions.
