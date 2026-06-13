from data import students

def view_students():
    if not students:
        print("No Students Found")
        return

    print("\n----- Student List -----")

    for student in students:
        print(
            f"Roll No: {student['roll_no']} | "
            f"Name: {student['name']} | "
            f"Course: {student['course']} | "
            f"Year: {student['year']}"
        )