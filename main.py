from add_student import add_student
from view_students import view_students
from search_student import search_student
from delete_student import delete_student

def main():
    while True:
        print("\n===== UNIVERSITY MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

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
            print("Invalid Choice! Please try again.")

if __name__ == "__main__":
    main()