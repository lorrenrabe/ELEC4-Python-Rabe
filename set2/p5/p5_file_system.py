
# Full Name: Lorren Rabe
# Section: IV-BSIT-A
# Activity: P5 - Student Information File System
# Date: December 4, 2026

import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "students.txt")


def load_students():
    students = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    students.append({
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    })

    except FileNotFoundError:
        print("No existing student records found. Starting with an empty list.")
    except ValueError:
        print("Warning: Invalid record found in the file.")

    return students


def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


def add_student(students):
    print("\n--- ADD STUDENT ---")

    student_id = input("Student ID: ").strip()

    if any(s["id"] == student_id for s in students):
        print("Student ID already exists!")
        return

    name = input("Full Name: ").strip()
    course = input("Course/Section: ").strip()

    if not student_id or not name or not course:
        print("All fields are required!")
        return

    try:
        average = float(input("General Average: "))

        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    })

    save_students(students)
    print("Student record added successfully!")


def display_students(students):
    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records available.")
        return

    for student in students:
        print(f"\nStudent ID: {student['id']}")
        print(f"Full Name: {student['name']}")
        print(f"Course/Section: {student['course']}")
        print(f"General Average: {student['average']:.2f}")

    print(f"\nTotal Students: {len(students)}")


def search_student(students):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print(f"Student ID: {student['id']}")
            print(f"Full Name: {student['name']}")
            print(f"Course/Section: {student['course']}")
            print(f"General Average: {student['average']:.2f}")
            return

    print("Student not found!")


def update_student(students):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Leave a field blank to keep its current value.")

            name = input(f"New Full Name ({student['name']}): ").strip()
            course = input(f"New Course/Section ({student['course']}): ").strip()
            average_input = input(
                f"New General Average ({student['average']}): "
            ).strip()

            if name:
                student["name"] = name

            if course:
                student["course"] = course

            if average_input:
                try:
                    average = float(average_input)

                    if not 0 <= average <= 100:
                        print("Average must be between 0 and 100.")
                        return

                    student["average"] = average

                except ValueError:
                    print("Invalid average! Please enter a number.")
                    return

            save_students(students)
            print("Student information updated successfully!")
            return

    print("Student not found!")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the Student Information File System!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
