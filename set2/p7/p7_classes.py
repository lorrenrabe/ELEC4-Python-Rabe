
# Full Name: Lorren Rabe
# Section: IV-BSIT-A
# Course: ELEC 4 - Python Programming
# Activity: P7 - Student Management System with Classes
# Date: December 3, 2026


# Student Class
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    # Getter method for the private grade attribute
    def get_grade(self):
        return self.__grade

    # Setter method that rejects invalid grade values
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True
        else:
            print("Invalid grade. Grade must be between 0 and 100.")
            return False

    # Display student information
    def display_info(self):
        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("General Average:", self.get_grade())

    # Update student information
    def update_info(self, name=None, course=None, grade=None):
        if name:
            self.name = name

        if course:
            self.course = course

        if grade is not None:
            self.set_grade(grade)


# Subject Class
class Subject:
    def __init__(self, subject_name, teacher):
        self.subject_name = subject_name
        self.teacher = teacher

    def display_subject(self):
        print("Subject:", self.subject_name)
        print("Teacher:", self.teacher)


# Section Class
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Add student objects to the section
    def add_student(self, student):
        self.students.append(student)

    # Display all students in the section
    def display_students(self):
        print("\n===== SECTION:", self.section_name, "=====")

        for student in self.students:
            student.display_info()


# Main Program
if __name__ == "__main__":

    # Create at least three student objects
    student1 = Student("202601", "Lorren Rabe", "BSIT", 95)
    student2 = Student("202602", "Kristel Rabe", "BSED", 92)
    student3 = Student("202603", "Reycon Rabe", "BS MATH", 89)

    # Create a Subject object
    subject = Subject("Python Programming", "IT Instructor")

    # Create a Section object
    section = Section("IV-BSIT-A")

    # Add students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display subject information
    print("===== SUBJECT INFORMATION =====")
    subject.display_subject()

    # Update one student's information
    print("\n===== UPDATE STUDENT =====")
    student1.update_info(grade=98)
    print("Lorren Rabe's grade updated successfully!")

    # Display all students
    section.display_students()

    # Demonstrate validation of private grade
    print("\n===== GRADE VALIDATION TEST =====")
    student2.set_grade(150)

    print("\nProgram completed successfully.")
