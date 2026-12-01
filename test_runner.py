
import subprocess
import sys

tests = [
    {
        "name": "Valid two subjects",
        "input": "2\nPython\n120\nMachine Learning\n90\n",
        "expected": ["Python Marks: 120.0", "Machine Learning Marks: 90.0",
                    "Percentage: 70.0", "Result: PASS", "Grade: B"]
    },
    {
        "name": "Invalid name followed by valid name",
        "input": "1\n123\nPython\n120\n",
        "expected": ["Invalid subject name", "Python Marks: 120.0", "Grade: A"]
    },
    {
        "name": "Valid name on fourth attempt",
        "input": "1\n123\n\n456\nPython\n120\n",
        "expected": ["Python Marks: 120.0", "Result: PASS"]
    },
    {
        "name": "Four invalid subject names",
        "input": "1\n123\n\n456\n789\n",
        "expected": ["Too many invalid attempts"],
        "forbidden": ["STUDENT PERFORMANCE REPORT"]
    },
    {
        "name": "Attempt counter resets for next subject",
        "input": "2\n123\n\n456\nPython\n100\n123\nML\n100\n",
        "expected": ["Python Marks: 100.0", "ML Marks: 100.0", "Result: PASS"]
    },
    {
        "name": "Non-numeric subject count",
        "input": "two\n",
        "expected": ["valid integer for the number of subjects"]
    },
    {
        "name": "Zero subjects",
        "input": "0\n",
        "expected": ["positive integer for the number of subjects"]
    },
    {
        "name": "Non-numeric marks",
        "input": "1\nPython\nabc\n",
        "expected": ["valid number for marks"]
    },
    {
        "name": "Marks above 150",
        "input": "1\nPython\n151\n",
        "expected": ["Marks must be between 0 and 150"]
    },
    {
        "name": "Student fails due to low marks",
        "input": "1\nPython\n39\n",
        "expected": ["Result: FAIL", "Grade: F"]
    }
]

passed = 0
failed = 0

print("\nSTUDENT PERFORMANCE ANALYZER - TEST RESULTS\n")

for test in tests:
    result = subprocess.run(
        [sys.executable, "college_mgmt.py"],
        input=test["input"],
        text=True,
        capture_output=True,
        timeout=5
    )

    output = result.stdout + result.stderr

    expected = test.get("expected", [])
    forbidden = test.get("forbidden", [])

    success = (
        all(item in output for item in expected)
        and all(item not in output for item in forbidden)
    )

    if success:
        print(f"PASS: {test['name']}")
        passed += 1
    else:
        print(f"FAIL: {test['name']}")
        failed += 1
        print("Expected:", expected)
        print("Forbidden:", forbidden)
        print("Actual output:\n", output)

print("\n------------------------------")
print("Total Tests:", len(tests))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("\nAll tests passed successfully!")
else:
    print("\nSome tests failed. Please review the errors.")
