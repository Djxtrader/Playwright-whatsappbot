"""
Student Grade Assignment Manager
"""

students = {}

def calculate_grade(mark):
    if 90 <= mark <= 100:
        return "A"
    elif 80 <= mark <= 89:
        return "B"
    elif 70 <= mark <= 79:
        return "C"
    elif 60 <= mark <= 69:
        return "D"
    elif 0 <= mark < 60:
        return "E"
    else:
        return "Invalid"

def add_student():
    name = input("Enter student name: ")

    try:
        mark = int(input("Enter marks (0-100): "))

        if mark < 0 or mark > 100:
            print("Invalid marks!")
            return

        grade = calculate_grade(mark)

        students[name] = {
            "Marks": mark,
            "Grade": grade
        }

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid marks.")

def display_students():

    if not students:
        print("\nNo student records found.")
        return

    print("\nStudent Records")
    print("-"*40)
    print(f{"Name":15} {'Marks':10} {'Grade'})
    print("-"*40)

    for name, data in students.items():
        print(f"{name:15} {data['Marks']:10} {data['Grade']}")

def search_student():

    name = input("Enter student name: ")

    if name in students:
        print("\nStudent Found")
        print("Marks :", students[name]["Marks"])
        print("Grade :", students[name]["Grade"])
    else:
        print("Student not found.")

def update_marks():

    name = input("Enter student name: ")

    if name in students:

        mark = int(input("Enter new marks: "))

        students[name]["Marks"] = mark
        students[name]["Grade"] = calculate_grade(mark)

        print("Record updated.")

    else:
        print("Student not found.")

def delete_student():

    name = input("Enter student name: ")

    if name in students:
        del students[name]
        print("Student deleted.")
    else:
        print("Student not found.")

if __name__ == '__main__':
    while True:

        print("\n====== Student Grade Manager ======")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_marks()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

