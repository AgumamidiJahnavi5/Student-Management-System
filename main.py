
import json
import os
from abc import ABC, abstractmethod

# File path for storing student records
DATA_FILE = os.path.join("data", "students.txt")


# Abstract Parent Class
class Person(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def display_info(self):
        pass


# Student Class
class Student(Person):

    def __init__(self, student_id, name, age, course, marks):
        super().__init__(name, age)
        self.__student_id = student_id
        self.__name = name
        self.__age = age
        self.__course = course
        self.__marks = marks

    # Encapsulation using private attributes
    @property
    def student_id(self):
        return self.__student_id

    def update_details(self, name, age, course, marks):
        self.__name = name
        self.__age = age
        self.__course = course
        self.__marks = marks
        self.name = name
        self.age = age

    def display_info(self):
        return (
            f"ID: {self.__student_id} | "
            f"Name: {self.__name} | "
            f"Age: {self.__age} | "
            f"Course: {self.__course} | "
            f"Marks: {self.__marks}"
        )

    def to_dict(self):
        return {
            "id": self.__student_id,
            "name": self.__name,
            "age": self.__age,
            "course": self.__course,
            "marks": self.__marks,
            "category": self.get_category()
        }

    def get_category(self):
        return "Regular Student"


# Inheritance and Method Overriding
class MeritStudent(Student):

    def display_info(self):
        return "[MERIT STUDENT] " + super().display_info()

    def get_category(self):
        return "Merit Student"


# Load records from file
def load_students():
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            records = json.load(file)

        students = []

        for record in records:
            student_class = (
                MeritStudent
                if record.get("category") == "Merit Student"
                else Student
            )

            student = student_class(
                record["id"],
                record["name"],
                record["age"],
                record["course"],
                record["marks"]
            )
            students.append(student)

        return students

    except json.JSONDecodeError:
        print("Warning: Student data file is empty or invalid.")
        return []
    except (OSError, KeyError, TypeError, ValueError) as error:
        print("Error loading records:", error)
        return []


# Save records into file
def save_students(students):
    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(
            [student.to_dict() for student in students],
            file,
            indent=4
        )


# Input validation
def get_valid_age():
    while True:
        try:
            age = int(input("Enter age: "))
            if age <= 0:
                print("Age must be greater than zero.")
            else:
                return age
        except ValueError:
            print("Please enter a valid whole number.")


def get_valid_marks():
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter valid numeric marks.")


# Add a student
def add_student(students):
    print("\n--- Add Student ---")

    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if any(s.student_id == student_id for s in students):
        print("Student ID already exists!")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    age = get_valid_age()
    course = input("Enter course: ").strip()

    if not course:
        print("Course cannot be empty.")
        return

    marks = get_valid_marks()

    if marks >= 85:
        student = MeritStudent(
            student_id, name, age, course, marks
        )
    else:
        student = Student(
            student_id, name, age, course, marks
        )

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# View all students
def view_students(students):
    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        # Polymorphism: calls the appropriate display_info()
        print(student.display_info())


# Search for a student
def search_student(students):
    print("\n--- Search Student ---")

    student_id = input("Enter student ID: ").strip()

    for student in students:
        if student.student_id == student_id:
            print("Student found!")
            print(student.display_info())
            return

    print("Student not found.")


# Update student details
def update_student(students):
    print("\n--- Update Student ---")

    student_id = input("Enter student ID: ").strip()

    for student in students:
        if student.student_id == student_id:

            name = input("Enter new name: ").strip()
            if not name:
                print("Name cannot be empty.")
                return

            age = get_valid_age()

            course = input("Enter new course: ").strip()
            if not course:
                print("Course cannot be empty.")
                return

            marks = get_valid_marks()

            student.update_details(name, age, course, marks)

            # Change category based on updated marks
            index = students.index(student)

            if marks >= 85 and not isinstance(student, MeritStudent):
                student = MeritStudent(
                    student_id, name, age, course, marks
                )
                students[index] = student

            elif marks < 85 and isinstance(student, MeritStudent):
                student = Student(
                    student_id, name, age, course, marks
                )
                students[index] = student

            save_students(students)
            print("Student details updated successfully!")
            return

    print("Student not found.")


# Delete a student
def delete_student(students):
    print("\n--- Delete Student ---")

    student_id = input("Enter student ID: ").strip()

    for student in students:
        if student.student_id == student_id:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# Main menu
def main():
    students = load_students()

    while True:
        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("================================")

        try:
            choice = int(input("Enter your choice (1-6): "))

            if choice == 1:
                add_student(students)

            elif choice == 2:
                view_students(students)

            elif choice == 3:
                search_student(students)

            elif choice == 4:
                update_student(students)

            elif choice == 5:
                delete_student(students)

            elif choice == 6:
                print("Thank you for using Student Management System!")
                break

            else:
                print("Invalid choice! Please select 1 to 6.")

        except ValueError:
            print("Please enter a valid menu number.")
        except OSError as error:
            print("File operation error:", error)


if __name__ == "__main__":
    main()
