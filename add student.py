from data import students

def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")
    year = input("Enter Year: ")

    students.append({
        "roll_no": roll_no,
        "name": name,
        "course": course,
        "year": year
    })

    print("Student Added Successfully")