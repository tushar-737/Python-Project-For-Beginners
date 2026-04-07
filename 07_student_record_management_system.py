students = {}

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = input("Enter marks: ")
        students[name] = marks
        print("Student added!")

    elif choice == "2":
        if students:
            for name, marks in students.items():
                print(name, ":", marks)
        else:
            print("No records found")

    elif choice == "3":
        name = input("Enter student name to update: ")
        if name in students:
            students[name] = input("Enter new marks: ")
            print("Record updated!")
        else:
            print("Student not found")

    elif choice == "4":
        name = input("Enter student name to delete: ")
        if name in students:
            del students[name]
            print("Record deleted!")
        else:
            print("Student not found")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice")