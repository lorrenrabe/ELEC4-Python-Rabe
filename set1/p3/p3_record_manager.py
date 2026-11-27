# Name: Lorren D. Rabe
# Section: IV-BSIT A
# Activity: P3 - Student Record Manager
# Date: November 21, 2026

# A list keeps the student names in the program.
students = []

# A set keeps normalized names to prevent duplicates.
student_names = set()


def add_student():
    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    normalized = name.casefold()

    if normalized in student_names:
        print("This student already exists.")
        return

    students.append(name)
    student_names.add(normalized)
    print(f"{name} successfully added!")


def remove_student():
    name = input("Enter the name to remove: ").strip()
    normalized = name.casefold()

    for student in students:
        if student.casefold() == normalized:
            students.remove(student)
            student_names.remove(normalized)
            print(f"{student} successfully removed.")
            return

    print("Student not found.")


def search_student():
    keyword = input("Enter a name or part of a name: ").strip().casefold()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    matches = [student for student in students if keyword in student.casefold()]

    if matches:
        print("\nSearch results:")
        for number, student in enumerate(sorted(matches, key=str.casefold), start=1):
            print(f"{number}. {student}")
    else:
        print("No matching student found.")


def display_students():
    if not students:
        print("\nNo student records available.")
        return

    print("\n========== STUDENT LIST ==========")

    for number, student in enumerate(sorted(students, key=str.casefold), start=1):
        print(f"{number}. {student}")

    print(f"Total students: {len(students)}")
    print("==================================")


def main():
    while True:
        print("\n===== STUDENT RECORD MANAGER =====")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Exiting Student Record Manager.")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()


# LIST VS. SET:
# A list is an ordered collection that can store duplicate values.
# I used a list to keep the student names for display and searching.
# A set stores unique values and is useful for checking duplicates quickly.
# I used a set of normalized names to prevent case-insensitive duplicates.



