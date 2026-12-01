
import re
import json
import os
from reprlib import recursive_repr


# ==========================================
# MODULE 1: STUDENT CLASS (OOP)
# ==========================================

class Student:

    def __init__(self, student_id, name, email, mobile, course, fees):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.mobile = mobile
        self.course = course
        self.fees = fees

    def display_details(self):
        print("\n--------------------------------")
        print("         STUDENT DETAILS")
        print("--------------------------------")
        print("Student ID :", self.student_id)
        print("Name       :", self.name)
        print("Email      :", self.email)
        print("Mobile     :", self.mobile)
        print("Course     :", self.course)
        print("Fees       :", self.fees)
        print("--------------------------------")

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "mobile": self.mobile,
            "course": self.course,
            "fees": self.fees
        }

# ==========================================
# MODULE 2: REGEX VALIDATION
# ==========================================

def validate_email(email):

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if re.fullmatch(pattern, email):
        return True
    return False


def validate_mobile(mobile):

    pattern = r'^[6-9][0-9]{9}$'

    if re.fullmatch(pattern, mobile):
        return True
    return False


# ==========================================
# MODULE 3 AND 4: STUDENT MANAGER
# ==========================================

class StudentManager:

    def __init__(self):
        self.students = []
        self.filename = "students.json"
        self.load_students()

    # --------------------------------------
    # LOAD STUDENTS FROM JSON FILE
    # --------------------------------------

    def load_students(self):

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("JSON must contain a list of students.")

            for record in data:
                student = Student(
                    record["student_id"],
                    record["name"],
                    record["email"],
                    record["mobile"],
                    record["course"],
                    record["fees"]
                )
                self.students.append(student)

            print("Student records loaded successfully!")

        except FileNotFoundError:
            print("JSON file not found. Creating a new record file.")
            self.students = []
            self.save_students()

        except json.JSONDecodeError:
            print("Error: JSON file contains invalid data.")
            print("Starting with an empty student list.")
            self.students = []

        except (KeyError, TypeError, ValueError) as error:
            print("Error in student records:", error)
            print("Starting with an empty student list.")
            self.students = []

    # --------------------------------------
    # SAVE STUDENTS INTO JSON FILE
    # --------------------------------------

    def save_students(self):

        try:
            data = []

            for student in self.students:
                data.append(student.to_dict())

            with open(self.filename, "w") as file:
                json.dump(data, file, indent=4)

            print("Records saved successfully!")

        except OSError as error:
            print("File saving error:", error)

    # --------------------------------------
    # REGISTER NEW STUDENT
    # --------------------------------------

    def add_student(self, student):

        # Validate email
        if not validate_email(student.email):
            print("Invalid Email Address!")
            return

        # Validate mobile
        if not validate_mobile(student.mobile):
            print("Invalid Mobile Number!")
            return

        # Check duplicate student ID
        for s in self.students:

            if s.student_id == student.student_id:
                print("Error: Student ID already exists!")
                return

        # Add student to list
        self.students.append(student)

        # Save records in JSON
        self.save_students()

        print("Student registered successfully!")

    # --------------------------------------
    # DISPLAY ALL STUDENTS
    # --------------------------------------

    def display_all_students(self):

        if len(self.students) == 0:
            print("No student records found.")
            return

        print("\n========== ALL STUDENT RECORDS ==========")

        for student in self.students:
            student.display_details()

        print("Total Students:", len(self.students))

    # --------------------------------------
    # TASK A: LINEAR SEARCH
    # --------------------------------------

    def search_student(self):

        try:
            search_id = int(input("Enter Student ID to search: "))

            found = False

            for student in self.students:

                if student.student_id == search_id:
                    print("\nStudent Found!")
                    student.display_details()
                    found = True
                    break

            if not found:
                print("Student Not Found!")

        except ValueError:
            print("Please enter a valid numeric Student ID.")

    # --------------------------------------
    # TASK B: MANUAL BUBBLE SORT
    # --------------------------------------

    def sort_students(self):

        if len(self.students) == 0:
            print("No students available for sorting.")
            return

        # Make a copy so original list is not changed
        sorted_students = self.students.copy()

        print("\nBefore Sorting:")

        for student in sorted_students:
            print(student.name)

        # Bubble Sort algorithm
        n = len(sorted_students)

        for i in range(n):

            for j in range(0, n - i - 1):

                if sorted_students[j].name.lower() > sorted_students[j + 1].name.lower():

                    # Swap students
                    sorted_students[j], sorted_students[j + 1] = (
                        sorted_students[j + 1],
                        sorted_students[j]
                    )

        print("\nAfter Sorting (Alphabetical Order):")

        for student in sorted_students:
            print(student.name)

        print("\nComplete Sorted Student Records:")

        for student in sorted_students:
            student.display_details()

    # --------------------------------------
    # TASK C: COURSE-WISE DICTIONARY COUNT
    # --------------------------------------

    def course_report(self):

        if len(self.students) == 0:
            print("No student records available.")
            return

        course_count = {}

        for student in self.students:

            course = student.course

            if course in course_count:
                course_count[course] += 1

            else:
                course_count[course] = 1

        print("\n========== COURSE-WISE STUDENT REPORT ==========")

        for course, count in course_count.items():
            print(f"{course:<25}: {count}")

        print("================================================")


# ==========================================
# MAIN APPLICATION MENU
# ==========================================

def main():

    manager = StudentManager()

    while True:

        print("\n========================================")
        print("    STUDENT RECORD MANAGEMENT SYSTEM")
        print("========================================")

        print("1. Register New Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Sort Students by Name")
        print("5. Course-wise Student Report")
        print("6. Exit")

        print("========================================")

        choice = input("Enter Your Choice: ").strip()

        # ----------------------------------
        # OPTION 1: REGISTER STUDENT
        # ----------------------------------

        if choice == "1":

            print("\n========== STUDENT REGISTRATION ==========")

            try:
                student_id = int(input("Enter Student ID: "))

                name = input("Enter Student Name: ").strip()

                email = input("Enter Email: ").strip()

                mobile = input("Enter Mobile Number: ").strip()

                course = input("Enter Course Name: ").strip()

                fees = float(input("Enter Course Fees: "))

                if fees < 0:
                    print("Fees cannot be negative.")
                    continue

                if not name or not course:
                    print("Name and course cannot be empty.")
                    continue

                # Create Student Object
                student = Student(
                    student_id,
                    name,
                    email,
                    mobile,
                    course,
                    fees
                )

                # Register student
                manager.add_student(student)

            except ValueError:
                print("Invalid input! Student ID and fees must be numeric.")

        # ----------------------------------
        # OPTION 2: DISPLAY ALL STUDENTS
        # ----------------------------------

        elif choice == "2":

            manager.display_all_students()

        # ----------------------------------
        # OPTION 3: SEARCH STUDENT
        # ----------------------------------

        elif choice == "3":

            manager.search_student()

        # ----------------------------------
        # OPTION 4: SORT STUDENTS
        # ----------------------------------

        elif choice == "4":

            manager.sort_students()

        # ----------------------------------
        # OPTION 5: COURSE REPORT
        # ----------------------------------

        elif choice == "5":

            manager.course_report()

        # ----------------------------------
        # OPTION 6: EXIT
        # ----------------------------------

        elif choice == "6":

            print("\nThank you for using Student Management System!")
            print("Application closed successfully.")
            break

        # ----------------------------------
        # INVALID MENU CHOICE
        # ----------------------------------

        else:

            print("Invalid choice! Please select between 1 and 6.")


# ==========================================
# PROGRAM STARTING POINT
# ==========================================

if __name__ == "__main__":
    main()
