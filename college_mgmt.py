
import sys

sub = []
students = []


# FUNCTION TO CALCULATE STUDENT RESULT

def calculate_result(marks):
    tot = sum(marks)
    avg = tot / len(marks)
    per = (tot / (len(marks) * 150)) * 100

    if all(i >= 40 for i in marks):
        a = "PASS"

        if per >= 90:
            b = "A+"
        elif per >= 80:
            b = "A"
        elif per >= 70:
            b = "B"
        elif per >= 60:
            b = "C"
        else:
            b = "D"

    else:
        a = "FAIL"
        b = "F"

    return tot, avg, per, a, b


# FUNCTION TO DISPLAY INDIVIDUAL REPORT

def display_report(student):
    tot, avg, per, a, b = calculate_result(student["marks"])

    print("\n\t STUDENT PERFORMANCE REPORT\n")

    print("Name:", student["name"])
    print("Roll Number:", student["roll_no"])

    for i in range(len(sub)):
        print(sub[i], "Marks:", student["marks"][i])

    print("\nTotal Marks:", tot)
    print("Average Marks:", round(avg, 2))
    print("Percentage:", round(per, 2), "%")
    print("Result:", a)
    print("Grade:", b)


# ENTER NUMBER OF SUBJECTS

try:
    n = int(input("Enter the number of subjects: "))
except ValueError:
    print("Invalid input. Enter a valid integer.")
    sys.exit()

if n <= 0:
    print("Enter a positive number of subjects.")
    sys.exit()


# ENTER SUBJECT NAMES

for i in range(n):
    att = 0

    while att < 4:
        subj = input(f"Enter the name of subject {i+1}: ").strip()

        if not subj or subj.isdigit():
            att += 1
            print("Invalid subject name.")

            if att == 4:
                print("Maximum attempts reached.")
                sys.exit()

        else:
            sub.append(subj)
            break


# ENTER NUMBER OF STUDENTS

try:
    student_count = int(input("\nEnter the number of students: "))
except ValueError:
    print("Invalid input. Enter a valid integer.")
    sys.exit()

if student_count <= 0:
    print("Enter a positive number of students.")
    sys.exit()


# COLLECT STUDENT DETAILS

for i in range(student_count):

    print(f"\n--- STUDENT {i+1} DETAILS ---")

    name = input("Enter student name: ").strip()

    if not name or name.isdigit():
        print("Invalid student name.")
        sys.exit()

    # ENTER UNIQUE ROLL NUMBER

    while True:
        try:
            roll_no = int(input("Enter roll number: "))
        except ValueError:
            print("Enter a valid roll number.")
            continue

        if roll_no <= 0:
            print("Roll number must be positive.")
            continue

        found = False

        for student in students:
            if student["roll_no"] == roll_no:
                found = True
                break

        if found:
            print("Roll number already exists. Enter another.")
        else:
            break

    # COLLECT MARKS

    marks = []

    for j in range(n):

        att = 0

        while att < 4:
            try:
                mark = float(input(f"Enter marks for {sub[j]}: "))
            except ValueError:
                print("Invalid input. Enter numeric marks.")
                att += 1
                continue

            if mark < 0 or mark > 150:
                print("Marks must be between 0 and 150.")
                att += 1
            else:
                marks.append(mark)
                break

            if att == 4:
                print("Maximum attempts reached.")
                sys.exit()

    # STORE STUDENT RECORD

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(student)

    print("Student record added successfully!")


# MAIN MENU

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Search Individual Student Report")
    print("2. Display All Student Reports")
    print("3. Display Class Analytics")
    print("4. Display Student Rankings")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # SEARCH INDIVIDUAL STUDENT

    if choice == "1":

        try:
            search_roll = int(input("Enter roll number: "))
        except ValueError:
            print("Invalid roll number.")
            continue

        found = False

        for student in students:
            if student["roll_no"] == search_roll:
                display_report(student)
                found = True
                break

        if not found:
            print("Student record not found.")

    # DISPLAY ALL REPORTS

    elif choice == "2":

        for student in students:
            display_report(student)

    # CLASS ANALYTICS

    elif choice == "3":

        percentages = []

        for student in students:
            tot, avg, per, a, b = calculate_result(student["marks"])
            percentages.append(per)

        class_avg = sum(percentages) / len(percentages)

        high = percentages[0]
        low = percentages[0]

        high_index = 0
        low_index = 0

        for i in range(len(percentages)):

            if percentages[i] > high:
                high = percentages[i]
                high_index = i

            if percentages[i] < low:
                low = percentages[i]
                low_index = i

        print("\n========== CLASS ANALYTICS ==========")
        print("Total Students:", len(students))
        print("Class Average:", round(class_avg, 2), "%")

        print("Topper:", students[high_index]["name"], "-", round(high, 2), "%")
        print("Lowest Performer:", students[low_index]["name"], "-", round(low, 2), "%")

    # STUDENT RANKINGS

    elif choice == "4":

        ranked_students = students.copy()

        # SORT STUDENTS BY PERCENTAGE

        for i in range(len(ranked_students)):

            for j in range(i + 1, len(ranked_students)):

                tot1, avg1, per1, a1, b1 = calculate_result(ranked_students[i]["marks"])
                tot2, avg2, per2, a2, b2 = calculate_result(ranked_students[j]["marks"])

                if per1 < per2:
                    temp = ranked_students[i]
                    ranked_students[i] = ranked_students[j]
                    ranked_students[j] = temp

        print("\n========== STUDENT RANKINGS ==========")

        for i in range(len(ranked_students)):

            tot, avg, per, a, b = calculate_result(ranked_students[i]["marks"])

            print(
                i + 1, ".",
                ranked_students[i]["name"],
                "| Roll No:", ranked_students[i]["roll_no"],
                "| Percentage:", round(per, 2), "%"
            )

    # EXIT

    elif choice == "5":

        print("Thank you for using Student Performance Analyzer!")
        break

    else:
        print("Invalid choice. Select between 1 and 5.")
