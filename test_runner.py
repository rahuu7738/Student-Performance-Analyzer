
import subprocess
import sys

program = "college_mgmt.py"

test_cases = [
    {
        "name": "A+ Grade",
        "marks": [95, 95, 95, 95, 95],
        "expected": ["Result: PASS", "Grade: A+"]
    },
    {
        "name": "A Grade",
        "marks": [85, 85, 85, 85, 85],
        "expected": ["Result: PASS", "Grade: A"]
    },
    {
        "name": "B Grade",
        "marks": [75, 75, 75, 75, 75],
        "expected": ["Result: PASS", "Grade: B"]
    },
    {
        "name": "C Grade",
        "marks": [65, 65, 65, 65, 65],
        "expected": ["Result: PASS", "Grade: C"]
    },
    {
        "name": "D Grade",
        "marks": [55, 55, 55, 55, 55],
        "expected": ["Result: PASS", "Grade: D"]
    },
    {
        "name": "Failed Student",
        "marks": [90, 90, 35, 90, 90],
        "expected": ["Result: FAIL", "Grade: F"]
    },
    {
        "name": "Invalid Marks",
        "marks": [110, 90, 80, 70, 60],
        "expected": ["Invalid marks"]
    }
]

passed = 0
failed = 0

print("\nSTUDENT PERFORMANCE ANALYZER - TEST REPORT")
print("=" * 50)

for test in test_cases:
    user_input = "\n".join(map(str, test["marks"])) + "\n"

    result = subprocess.run(
        [sys.executable, program],
        input=user_input,
        capture_output=True,
        text=True
    )

    output = result.stdout

    if all(item in output for item in test["expected"]):
        print(f"PASS: {test['name']}")
        passed += 1
    else:
        print(f"FAIL: {test['name']}")
        print("Expected:", test["expected"])
        print("Actual output:\n", output)
        if result.stderr:
            print("Error:", result.stderr)
        failed += 1

print("=" * 50)
print(f"Total Tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if failed == 0:
    print("\nAll tests passed successfully!")
else:
    print("\nSome tests need attention.")
