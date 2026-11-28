# Name: Lorren D. Rabe
# Section: IV-BSIT A
# Activity: P2 - Custom Module: student_utils
# Date: November 21, 2026

import student_utils
from student_utils import calculate_average, determine_status
from datetime import datetime


def get_grades():
    grades = []

    while True:
        try:
            count = int(input("How many grades will you enter? "))
            if count > 0:
                break
            print("Enter at least one grade.")
        except ValueError:
            print("Please enter a whole number.")

    for number in range(1, count + 1):
        while True:
            try:
                grade = float(input(f"Enter grade {number}: "))
                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                print("Grade must be from 0 to 100.")
            except ValueError:
                print("Invalid input. Enter a number.")

    return grades


def main():
    print("===== STUDENT GRADE REPORT =====")
    print("Student: Lorren D. Rabe")

    grades = get_grades()

    # Module import style: module.function()
    highest = student_utils.get_highest_grade(grades)
    lowest = student_utils.get_lowest_grade(grades)

    # Direct import style: imported_function()
    average = calculate_average(grades)
    status = determine_status(grades)

    print("\n========== RESULTS ==========")
    print(f"Grades: {grades}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {highest:.2f}")
    print(f"Lowest: {lowest:.2f}")
    print(f"Status: {status}")
    print("Report generated:", datetime.now().strftime("%B %d, %Y %I:%M %p"))
    print("=============================")


if __name__ == "__main__":
    main()