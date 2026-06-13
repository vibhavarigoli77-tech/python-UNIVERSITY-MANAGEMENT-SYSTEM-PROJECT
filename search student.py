from data import students

def search_student():
    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found")
            print("Roll No :", student["roll_no"])
            print("Name    :", student["name"])
            print("Course  :", student["course"])
            print("Year    :", student["year"])
            return

    print("Student Not Found")