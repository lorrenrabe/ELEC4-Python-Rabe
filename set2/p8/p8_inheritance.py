# Full Name: Lorren Rabe
# Section: IV-BSIT-A
# Course: ELEC 4 - Python Programming
# Activity: P8 - Inheritance and Polymorphism
# Date: December 3, 2026


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


# Child class that inherits from Person
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    # Override the parent's introduce() method
    def introduce(self):
        print(
            f"I am {self.name}, a {self.age}-year-old student "
            f"taking {self.course}."
        )


# Another child class that inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the parent's introduce() method
    def introduce(self):
        print(
            f"I am {self.name}, a {self.age}-year-old teacher "
            f"teaching {self.subject}."
        )


def main():
    print("===== INHERITANCE AND POLYMORPHISM =====")

    # Create objects from different classes
    people = [
        Student("Lorren Rabe", 21, "BSIT"),
        Teacher("Jordan Reyes", 35, "Python Programming"),
        Student("Kristel Rabe", 20, "BSED")
    ]

    # Demonstrate polymorphism
    print("\n===== PEOPLE INTRODUCTIONS =====")

    for person in people:
        person.introduce()

    print("\nProgram completed successfully.")


if __name__ == "__main__":
    main()


# Inheritance is demonstrated because Student and Teacher inherit
# common attributes and methods from the Person parent class.
# Both child classes use super().__init__() to initialize name and age.
# Each child class overrides the introduce() method with its own output.
# Polymorphism is demonstrated by storing different objects in one list.
# The same introduce() method call produces different outputs.