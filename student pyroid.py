students = []

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    students.append({
        "roll": roll,
        "name": name,
        "course": course
    })
    print("Student Added Successfully!\n")

def view_students():
    if not students:
        print("No Records Found.\n")
    else:
        print("\nStudent Records")
        print("-" * 40)
        for s in students:
            print(f"Roll No : {s['roll']}")
            print(f"Name    : {s['name']}")
            print(f"Course  : {s['course']}")
            print("-" * 40)

def search_student():
    roll = input("Enter Roll No to Search: ")
    for s in students:
        if s["roll"] == roll:
            print("\nRecord Found")
            print(s)
            return
    print("Student Not Found.\n")

def delete_student():
    roll = input("Enter Roll No to Delete: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Record Deleted Successfully!\n")
            return
    print("Student Not Found.\n")

while True:
    print("\n===== Student Record Management =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")