# Name: Lorren D. Rabe
# Section: IV-BSIT A
# Activity: P2 - Custom Module: student_utils
# Date: November 21, 2026

def calculate_average(grades):
    return sum(grades) / len(grades)


def determine_status(grades):
    if calculate_average(grades) >= 75:
        return "PASSED"
    return "FAILED"


def get_highest_grade(grades):
    return max(grades)


def get_lowest_grade(grades):
    return min(grades)



