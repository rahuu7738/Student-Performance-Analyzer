
# Student Performance Analyzer

A Python-based command-line application that analyzes student academic performance by calculating total marks, average, percentage, grades, and pass/fail status.

## Overview

The Student Performance Analyzer is a Python project developed to practise programming fundamentals, loops, lists, input validation, conditional logic, and automated testing.

Version 2 allows users to dynamically select the number of subjects and enter their subject names and marks.

## Features

- Dynamically accepts the number of subjects.
- Accepts subject names and marks from the user.
- Stores subject names and marks in separate lists.
- Validates subject names with a maximum of four attempts.
- Handles non-numeric input using exception handling.
- Accepts marks between 0 and 150 per subject.
- Calculates total marks, average, and percentage.
- Determines PASS or FAIL status.
- Assigns grades based on percentage.
- Includes automated testing using Python subprocess.

## Technologies Used

- Python
- Python Standard Library
- Git
- GitHub

## Project Structure

```text
Student-Performance-Analyzer/
│
├── college_mgmt.py
├── test_runner.py
└── README.md
```

## Grading System

| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| Below 60 | D |

### Passing Criteria

- A student must score at least 40 marks in every subject.
- If any subject has fewer than 40 marks, the result is FAIL and the grade is F.

### Marks Calculation

- Total Marks = Sum of all subject marks.
- Average Marks = Total Marks / Number of Subjects.
- Percentage = (Total Marks / Maximum Possible Marks) × 100.
- Maximum Possible Marks = Number of Subjects × 150.

## How to Run

Clone the repository:

```bash
git clone https://github.com/rahuu7738/Student-Performance-Analyzer.git
```

Navigate into the project:

```bash
cd Student-Performance-Analyzer
```

Run the application:

```bash
python college_mgmt.py
```

Run automated tests:

```bash
python test_runner.py
```

## Automated Testing

The test runner checks:

1. Valid subject and marks input.
2. Invalid subject name followed by valid input.
3. Valid subject name on the fourth attempt.
4. Termination after four invalid attempts.
5. Attempt counter reset for the next subject.
6. Non-numeric subject count.
7. Zero or negative subject count.
8. Non-numeric marks.
9. Marks outside the permitted range.
10. Student failure due to low marks.

## Concepts Practised

- Variables and data types
- User input and type conversion
- Lists and append()
- for and while loops
- Nested loops
- break and sys.exit()
- try-except exception handling
- Conditional statements
- Built-in functions: sum(), len(), all()
- Automated testing
- Git and GitHub

## Version History

### V1
- Fixed five predefined subjects.
- Basic marks calculation.
- PASS/FAIL and grade determination.
- Initial automated tests.

### V2
- Dynamic subject selection.
- Separate lists for subject names and marks.
- Subject name validation with four attempts.
- Marks validation with a maximum of 150.
- Dynamic total, average, and percentage calculation.
- Updated automated test coverage.

## Future Improvements

- Support multiple student records.
- Use dictionaries to organize student data.
- Implement reusable functions.
- Store student records in CSV files.
- Perform data analysis and visualization.

---

Developed as part of my Python programming and AI Engineering learning journey.
