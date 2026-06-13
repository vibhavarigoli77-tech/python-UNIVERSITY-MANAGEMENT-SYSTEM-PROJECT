from data import students

def delete_student():
    roll_no = input("Enter Roll Number To Delete: ")

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student Deleted Successfully")
            return

    print("Student Not Found")