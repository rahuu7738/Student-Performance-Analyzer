# Student Performance Analyzer

A Python-based command-line application that analyzes student academic performance by calculating total marks, average, percentage, grades, and pass/fail status.

## Overview

The Student Performance Analyzer is a beginner-friendly Python project developed to practise programming fundamentals, conditional logic, input validation, and automated testing.

The current version accepts marks for five predefined subjects and generates a performance report based on the entered marks.

## Features

- Accepts marks for five predefined subjects.
- Validates marks within the range of 0–100.
- Calculates total marks.
- Calculates average marks.
- Calculates overall percentage.
- Determines PASS or FAIL status.
- Assigns grades based on percentage.
- Includes automated test cases for verifying program functionality.

## Technologies Used

- **Language:** Python
- **Testing:** Python subprocess module
- **Version Control:** Git
- **Repository Hosting:** GitHub

## Project Structure

```text
Student-Performance-Analyzer/
│
├── college_mgmt.py
├── test_runner.py
└── README.md
```

## Grading Criteria

| Percentage | Grade |
|---|---|
| 90–100% | A+ |
| 80–89% | A |
| 70–79% | B |
| 60–69% | C |
| Below 60% | D |

**Passing Criteria:** A student must score at least 40 marks in every subject to pass. If any subject has marks below 40, the overall result is FAIL and the grade is F.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/rahuu7738/Student-Performance-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd Student-Performance-Analyzer
```

### 3. Run the application

```bash
python college_mgmt.py
```

### 4. Run automated tests

```bash
python test_runner.py
```

No external Python packages are required for the current version.

## Sample Output

```text
STUDENT PERFORMANCE REPORT

Python Marks: 85
Machine Learning Marks: 90
Deep Learning Marks: 75
Natural Language Processing Marks: 80
Database Management Marks: 70

Total Marks: 400
Average Marks: 80.0
Percentage: 80.0 %

Result: PASS
Grade: A
```

## Testing

The project includes an automated test runner that checks seven scenarios:

- A+ Grade
- A Grade
- B Grade
- C Grade
- D Grade
- Failed Student
- Invalid Marks

**Latest test result:** 7/7 test cases passed.

## Current Version

**V1 – Fixed Subject Performance Analysis**

The current version uses five predefined subjects. Future versions will introduce more flexible student and subject management.

## Planned Improvements

- Dynamic subject selection and marks entry.
- Better handling of non-numeric input.
- Support for multiple student records.
- Code modularization using functions.
- File handling and CSV integration.
- Student performance data analysis.

## Learning Outcomes

Through this project, I am practising:

- Python variables and data types.
- User input and type conversion.
- Conditional statements.
- Logical operators.
- Input validation.
- Automated testing.
- Git and GitHub version control.

---

**Developed as part of my Python programming and AI Engineering learning journey.**
