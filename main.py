import json
import os

FILE_NAME = "students.json"

def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

students = load_students()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        students.append({
            "name": name,
            "age": age,
            "course": course
        })

        save_students(students)
        print("Student Added Successfully!")

    elif choice == "2":
        if not students:
            print("No Student Found")
        else:
            for i, student in enumerate(students, 1):
                print(f"{i}. {student['name']} | {student['age']} | {student['course']}")

    elif choice == "3":
        search = input("Enter Name: ").lower()

        found = False
        for student in students:
            if student["name"].lower() == search:
                print(student)
                found = True

        if not found:
            print("Student Not Found")

    elif choice == "4":
        search = input("Enter Student Name: ").lower()

        for student in students:
            if student["name"].lower() == search:
                student["age"] = input("New Age: ")
                student["course"] = input("New Course: ")
                save_students(students)
                print("Updated Successfully")
                break
        else:
            print("Student Not Found")

    elif choice == "5":
        search = input("Enter Student Name: ").lower()

        for student in students:
            if student["name"].lower() == search:
                students.remove(student)
                save_students(students)
                print("Deleted Successfully")
                break
        else:
            print("Student Not Found")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")