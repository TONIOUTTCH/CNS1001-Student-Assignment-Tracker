# Student Assignment Tracker

## 1. Project Title
**Student Assignment Tracker**

## 2. Student Information

**Course:** CNS1001 – Contemporary Programming  
**Section:** CNS 1001  
**Programming Language:** Python 3.14  
**Project Type:** Group Project  
**Group Number:** Group 6

### Group Members

| No. | Name             | Student ID |
|-----|------------------|------------|
| 1   | Antonio Rattery  | 2602967    |
| 2   | Gareth Stuart    | 2602973    |
| 3   | Zaleke Grandison | 2608146    |
| 4   | Aswani Forest    | 2602805    |

## 3. Problem Statement

Students often have difficulty keeping track of assignments, their course information, due dates, and completion status. Without an organized system, assignments may be forgotten or submitted late.

The Student Assignment Tracker was developed to provide a simple way for students to manage their assignments in one place.

## 4. Program Description

The Student Assignment Tracker is a menu-driven Python program that allows users to:

- Add new assignments.
- View all saved assignments.
- Mark assignments as completed.
- Delete assignments.
- Search for assignments.
- View a summary of assignment progress.

The program uses a menu that allows users to select the action they want to perform. It continues running until the user chooses to exit.

**Note:** Assignment information is stored in the program while it is running. The current version does not permanently save assignments after the program closes.

## 5. Programming Concepts Used

The project demonstrates the following programming concepts:

- **Variables:** Store assignment information and user choices.
- **Lists:** Store multiple assignments.
- **Dictionaries:** Store individual assignment details, including the assignment name, course, due date, and status.
- **Functions:** Divide the program into smaller sections to perform specific tasks.
- **Loops:** Keep the menu running and repeat input prompts when necessary.
- **Conditional statements:** Determine which action to perform based on the user's selection.
- **Input and output:** Receive information from users and display results.
- **Exception handling:** Handle invalid date entries using `try` and `except`.
- **Input validation:** Check that required information is entered in the correct format.

## 6. How to Run the Program

1. Ensure Python 3.14 or a compatible Python 3 version is installed.
2. Download or clone the project repository from GitHub.
3. Open the project folder in PyCharm or another Python IDE.
4. Open the main Python file.
5. Run the program.
6. Follow the displayed menu and enter the number corresponding to the action you want to perform.

## 7. Libraries Used

The project uses Python's built-in libraries:

- `re` – Used to validate course code formats.
- `datetime` – Used to validate assignment due dates.

## 8. Sample Inputs and Outputs

**Sample assignment information:**

- Assignment Name: Programming Project
- Course Code: COM 2222
- Due Date: 2026-12-11

**Expected result:** The assignment is added successfully and can be viewed in the assignment list.

**Sample menu:**

1. Add Assignment
2. View Assignments
3. Mark Assignment as Completed
4. Delete Assignment
5. Search Assignment
6. View Summary
7. Exit

## 9. Manual Testing

The following tests were used to check the program's functionality:

| Test | Test Description                | Expected Result                        |
|------|---------------------------------|----------------------------------------|
| T01  | Enter an empty assignment name  | Program requests a valid name          |
| T02  | Enter an invalid course code    | Program rejects the course code        |
| T03  | Enter a valid course code       | Program accepts the course code        |
| T04  | Enter an invalid date           | Program requests a valid date          |
| T05  | Enter a valid date              | Program accepts the date               |
| T06  | Enter an invalid menu option    | Program displays an error message      |
| T07  | Add an assignment               | Assignment is added successfully       |
| T08  | View assignments                | Saved assignments are displayed        |
| T09  | Mark an assignment as completed | Assignment status changes to completed |
| T10  | Delete an assignment            | Selected assignment is removed         |
| T11  | View summary                    | Program displays assignment statistics |


## 10. Challenges and Lessons Learned

During the development of this project, the group worked on understanding how to organize a Python program using functions, lists, and dictionaries.

Some challenges included validating user input, handling incorrect dates, organizing the menu system, and ensuring that the program returned to the menu after completing an operation and also working in seperate locations as a group.

The project helped the group improve its understanding of Python programming, problem-solving, debugging, teamwork, and program testing.

## 11. AI Disclosure and References

AI tools were consulted for programming concept explanations, syntax clarification, and debugging assistance during development.

We asked the ai to check for any mistakes and correct them.
The ai also assisted with understanding the concepts before we drafted any of our line of codes.

**References:**
- Python Software Foundation. (n.d.). *Python documentation*. https://docs.python.org/3/

## 12. Declaration of Authorship

We declare that this project represents the work and contributions of the approved group members. All external resources and assistance have been acknowledged where applicable. We understand that we are responsible for the submitted program and its contents.

## 13. Member Contribution Report

| Group Member               | Contributions                                                                           |
|----------------------------|-----------------------------------------------------------------------------------------|
| Antonio Rattery (2602967)  | Drafted the initial project idea and proposed the problem the program would solve.      |
| Gareth Stuart (2602973)    | Assisted with writing sections of the program code.                                     |
| Zaleke Grandison (2608146) | Assisted with the presentation and contributed to writing sections of the program code. |
| Aswani Forest (2602805)    | Assisted with final submission checks to ensure the project was ready for submission.   |

**Group Project:** Student Assignment Tracker  
**Course:** CNS1001 – Contemporary Programming
