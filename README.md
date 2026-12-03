
# Student Performance Analyzer

A Python-based command-line application that collects student marks, calculates academic performance, and generates individual and class-level performance reports.

## Overview

The Student Performance Analyzer started with a simple objective: automate student result calculations.

With each version, the application was improved by adding dynamic subject handling, multiple student records, report generation, and class performance analysis.

The project is developed incrementally to practise Python programming concepts through practical implementation.

## Features

### V1 – Basic Student Performance Analysis
- Accepts marks for five predefined subjects.
- Calculates total marks, average, and percentage.
- Determines pass/fail status.
- Assigns grades based on percentage.

### V2 – Dynamic Subject Management
- Allows users to enter the number of subjects.
- Accepts subject names dynamically.
- Collects marks for each subject.
- Validates subject names and marks.
- Handles invalid numeric inputs.
- Generates a student performance report.

### V3 – Multiple Student Management
- Accepts multiple student records.
- Collects student name and unique roll number.
- Stores student details using dictionaries.
- Stores multiple student records in a list.
- Generates individual student reports.
- Searches students using roll numbers.
- Displays reports of all students.
- Calculates class average percentage.
- Identifies the topper and lowest performer.
- Generates student rankings based on percentage.

## Technologies Used

- Python 3
- VS Code
- Git and GitHub

## Python Concepts Practised

- Variables and data types
- Conditional statements
- For and while loops
- Lists and dictionaries
- Functions and return statements
- List methods such as `append()`
- Input validation
- Exception handling using `try-except`
- Nested loops
- Searching and sorting
- Basic data processing

## Project Structure

```text
Student-Performance-Analyzer/
│
├── college_mgmt.py
├── test_runner.py
├── README.md
└── ...
```

## How to Run

### Prerequisites
- Python 3 installed on your system.
- A code editor or terminal.

### Steps

1. Clone the repository:

```bash
git clone https://github.com/rahuu7738/Student-Performance-Analyzer.git
```

2. Navigate to the project directory:

```bash
cd Student-Performance-Analyzer
```

3. Run the application:

```bash
python college_mgmt.py
```

## Application Menu – V3

```text
========== MAIN MENU ==========

1. Search Individual Student Report
2. Display All Student Reports
3. Display Class Analytics
4. Display Student Rankings
5. Exit
```

## Learning Approach

This project is being developed version by version rather than building the complete application at once.

Each version introduces new programming concepts and improves the existing application through practical implementation, problem-solving, and debugging.

## Future Improvements

- V4: Improved modular structure and code organisation.
- V5: File handling and CSV-based student data storage.
- V6: Data analysis and visualisation.

## Author

Rahul Pal

MSc Computer Science  
Somaiya Vidya Vihar University

GitHub: https://github.com/rahuu7738
