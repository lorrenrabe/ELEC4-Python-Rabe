# Name: Lorren D. Rabe
# Section: IV-BSIT A
# Activity: P1 - Student Grade Calculator
# Date: November 21, 2026

# Global variable: stores the grades entered by the user.
grades = []


def enter_grades():
    """Ask for grades and validate every entry."""
    entered_grades = []

    while True:
        try:
            count = int(input("How many grades will you enter? "))

            if count > 0:
                break

            print("Please enter at least one grade.")

        except ValueError:
            print("Invalid input. Enter a whole number.")

    for number in range(1, count + 1):
        while True:
            try:
                grade = float(input(f"Enter grade {number}: "))

                if 0 <= grade <= 100:
                    entered_grades.append(grade)
                    break

                print("Grade must be between 0 and 100.")

            except ValueError:
                print("Invalid grade. Please enter a number.")

    return entered_grades


def calculate_average(grades):
    """Return the average of the grades."""
    return sum(grades) / len(grades)


def get_highest_grade(grades):
    """Return the highest grade."""
    return max(grades)


def get_lowest_grade(grades):
    """Return the lowest grade."""
    return min(grades)


def determine_status(grades):
    """Return PASSED or FAILED based on a 75 average."""
    average = calculate_average(grades)

    if average >= 75:
        return "PASSED"

    return "FAILED"


def display_results(grades):
    """Display the computed grade results."""
    if not grades:
        print("\nNo grades available. Enter grades first.")
        return

    print("\n========== STUDENT GRADE REPORT ==========")
    print("Student: Lorren D. Rabe")
    print(f"Grades: {grades}")
    print(f"Average: {calculate_average(grades):.2f}")
    print(f"Highest Grade: {get_highest_grade(grades):.2f}")
    print(f"Lowest Grade: {get_lowest_grade(grades):.2f}")
    print(f"Status: {determine_status(grades)}")
    print("===========================================")


def main():
    global grades

    while True:
        print("\n===== STUDENT GRADE CALCULATOR =====")
        print("1. Enter Grades")
        print("2. View Results")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            grades = enter_grades()
            print("\nGrades successfully recorded!")

        elif choice == "2":
            display_results(grades)

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid menu selection. Please try again.")


if __name__ == "__main__":
    main()


# LOCAL AND GLOBAL VARIABLES:
# The grades variable outside the functions is global because it can be
# accessed throughout the program. The entered_grades variable inside
# enter_grades() is local because it exists only inside that function.
# The global keyword allows main() to update the global grades variable.