file_name = "students.txt"
def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    grade = input("Enter grade: ")

    file = open(file_name, "a")
    file.write(name + "," + age + "," + grade + "\n")
    file.close()
    print("Student added")
def view_students():
    file = open(file_name, "r")
    data = file.readlines()
    file.close()

    for line in data:
        name, age, grade = line.strip().split(",")
        print("Name:", name, "Age:", age, "Grade:", grade)
def update_student():
    name = input("Enter student name to update: ")
    file = open(file_name, "r")
    data = file.readlines()
    file.close()

    file = open(file_name, "w")
    for line in data:
        sname, age, grade = line.strip().split(",")
        if sname == name:
            age = input("Enter new age: ")
            grade = input("Enter new grade: ")
            file.write(name + "," + age + "," + grade + "\n")
        else:
            file.write(line)
    file.close()
    print("Student updated")
def delete_student():
    name = input("Enter student name to delete: ")
    file = open(file_name, "r")
    data = file.readlines()
    file.close()

    file = open(file_name, "w")
    for line in data:
        sname, age, grade = line.strip().split(",")
        if sname != name:
            file.write(line)
    file.close()
    print("Student deleted")
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")