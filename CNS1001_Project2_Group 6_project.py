
import re
from datetime import datetime

assignments = []


# 1. DISPLAY MENU
def display_menu():
    print("\nSTUDENT ASSIGNMENT TRACKER")
    print("--------------------------")
    print("1. Add Assignment")
    print("2. View Assignments")
    print("3. Mark Assignment as Completed")
    print("4. Delete Assignment")
    print("5. Search Assignments")
    print("6. View Summary")
    print("7. Exit")
    print("--------------------------")


# 2. ADD ASSIGNMENT
def add_assignment():


    while True:
        a_name = input("\nPlease enter your Assignment name: ").strip()

        if a_name == "":
            print("Assignment name cannot be empty.")
        else:
            break


    while True:
        course = input("Please enter your course code (Format: AAA 1234): ").strip().upper()

        if re.fullmatch(r"[A-Z]{3} [0-9]{4}", course):
            break
        else:
            print("Invalid course code. Use the format AAA 1234.")


    while True:
        due_date = input("Please enter your due date (YYYY-MM-DD): ").strip()

        try:
            valid_date = datetime.strptime(due_date, "%Y-%m-%d")

            if valid_date.strftime("%Y-%m-%d") == due_date:
                break
            else:
                print("Invalid date. Please use YYYY-MM-DD.")

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")


    assignment = {
        "name": a_name,
        "course": course,
        "due_date": due_date,
        "status": "pending"
    }

    assignments.append(assignment)

    print("\nAssignment added successfully!")


# 3. VIEW ASSIGNMENTS
def view_assignments():

    if len(assignments) == 0:
        print("No Assignments Available.")

    else:
        print("\nYOUR ASSIGNMENTS")
        print("--------------------------")

        for assignment in assignments:
            print("Name:", assignment["name"])
            print("Course:", assignment["course"])
            print("Due Date:", assignment["due_date"])
            print("Status:", assignment["status"])
            print("--------------------------")


# 4. MARK ASSIGNMENT AS COMPLETED
def mark_completed():

    if len(assignments) == 0:
        print("No Assignments Available.")

    else:
        view_assignments()

        while True:
            search_name = input("\nEnter the assignment completed: ").strip()

            if search_name == "":
                print("Assignment name cannot be empty.")
            else:
                break

        found = False

        for assignment in assignments:

            if assignment["name"].lower() == search_name.lower():

                assignment["status"] = "completed"

                print("Assignment marked as completed!")

                found = True
                break

        if not found:
            print("Assignment not found.")


# 5. DELETE ASSIGNMENT
def delete_assignment():

    if len(assignments) == 0:
        print("No Assignments Available.")

    else:
        view_assignments()

        while True:
            search_name = input("\nEnter assignment name to delete: ").strip()

            if search_name == "":
                print("Assignment name cannot be empty.")
            else:
                break

        found = False

        for assignment in assignments:

            if assignment["name"].lower() == search_name.lower():

                assignments.remove(assignment)

                print("Assignment deleted successfully!")

                found = True
                break

        if not found:
            print("Assignment not found.")


# 6. SEARCH ASSIGNMENT
def search_assignment():

    if len(assignments) == 0:
        print("No Assignments Available.")

    else:
        while True:
            search_name = input("Enter assignment name to search: ").strip()

            if search_name == "":
                print("Assignment name cannot be empty.")
            else:
                break

        found = False

        for assignment in assignments:

            if assignment["name"].lower() == search_name.lower():

                print("\nASSIGNMENT FOUND!")
                print("Name:", assignment["name"])
                print("Course:", assignment["course"])
                print("Due Date:", assignment["due_date"])
                print("Status:", assignment["status"])

                found = True
                break

        if not found:
            print("Assignment not found.")


# 7. VIEW SUMMARY
def view_summary():

    if len(assignments) == 0:
        print("No Assignments Available.")

    else:
        total = len(assignments)
        completed = 0
        pending = 0

        for assignment in assignments:

            if assignment["status"].lower() == "completed":
                completed += 1

            elif assignment["status"].lower() == "pending":
                pending += 1

        percentage = (completed / total) * 100

        print("\nASSIGNMENT SUMMARY")
        print("--------------------------")
        print("Total Assignments:", total)
        print("Completed:", completed)
        print("Pending:", pending)
        print("Completion Rate:", round(percentage, 2), "%")


# 8. MAIN PROGRAM
def main():

    while True:
        display_menu()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_assignment()

        elif choice == "2":
            view_assignments()

        elif choice == "3":
            mark_completed()

        elif choice == "4":
            delete_assignment()

        elif choice == "5":
            search_assignment()

        elif choice == "6":
            view_summary()

        elif choice == "7":
            print("\nThank you for using the Student Assignment Tracker!")
            break

        else:
            print("Invalid option. Please try again.")


# START PROGRAM
if __name__ == "__main__":
    main()
