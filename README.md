# Student Assignment Tracker

## 1. Project Title

**Student Assignment Tracker**

## 2. Student Information

- **Full Name:** Antonio Rattery
- **Student ID:** 2602967,
- **Course:** CNS1001 – Contemporary Programming
- **Project Type:** Group Assignment


- **Full Name:** Gareth Stuart
- **Student ID:** 2602973
- **Course:** CNS1001 – Contemporary Programming
- **Project Type:** Group Assignment 


- **Full Name:** Zaleke Grandison
- **Student ID:** 2608146
- **Course:** CNS1001 – Contemporary Programming
- **Project Type:** Group Assignment


- **Full Name:** 
- **Student ID:** 
- **Course:** CNS1001 – Contemporary Programming
- **Project Type:** Group Assignment


- **Full Name:** 
- **Student ID:** 
- **Course:** CNS1001 – Contemporary Programming
- **Project Type:** Group Assignment


## 3. Problem Statement

Students often have multiple assignments from different courses, each with its own due date. Keeping track of these deadlines using memory can lead to forgotten assignments, missed deadlines and poor time management.

The Student Assignment Tracker was developed to help students organise and monitor their academic assignments. It provides a simple way to record assignment details, check their status and keep track of completed and pending work.

The intended users are students who want a simple system to manage their academic workload.

## 4. Program Description

The Student Assignment Tracker is a menu-driven Python application that allows users to manage their academic assignments.

The program provides seven main options:

1. **Add Assignment:** Allows users to enter an assignment name, course code and due date.
2. **View Assignments:** Displays all assignments and their details.
3. **Mark Assignment as Completed:** Allows users to update an assignment's status from pending to completed.
4. **Delete Assignment:** Removes a selected assignment.
5. **Search Assignments:** Searches for an assignment using its name.
6. **View Summary:** Displays the total number of assignments, completed assignments, pending assignments and completion rate.
7. **Exit:** Closes the application.

Each assignment is stored with four details:

- Assignment name
- Course code
- Due date
- Status (pending or completed)

The program currently stores assignments in a Python list containing dictionaries. The information is kept in memory while the program is running. When the program closes, the assignments are lost because permanent file storage has not been implemented.

## 5. Programming Concepts Used

The following Python programming concepts were used:

- **Functions:** Functions such as `add_assignment()`, `view_assignments()`, `mark_completed()`, `delete_assignment()`, `search_assignment()` and `view_summary()` divide the program into smaller tasks. The `main()` function controls the overall program.
- **Lists:** The `assignments` list stores multiple assignment records.
- **Dictionaries:** Each assignment is stored as a dictionary containing its name, course, due date and status.
- **Loops:** `while` loops keep the menu running and repeat input requests until valid information is entered. `for` loops are used to go through the assignments.
- **Conditional Statements:** `if`, `elif` and `else` statements control decisions, such as checking assignment status and menu selections.
- **Input and Output:** The `input()` function collects information from users, while `print()` displays menus, assignment details and messages.
- **Input Validation:** The `.strip()` method removes unnecessary spaces. Regular expressions are used to validate course codes, while date validation checks that dates follow the required format.
- **Exception Handling:** `try` and `except ValueError` are used to handle invalid date entries without crashing the program.
- **String Methods:** Methods such as `.lower()` allow assignment names to be compared without being affected by uppercase or lowercase letters.

## 6. How to Run the Program

The program was developed using Python 3.14 and PyCharm.

Follow these steps to run the application:

1. Install Python 3.14 or a compatible version.
2. Open the project folder containing `project.py`.
3. Open the terminal in that folder.
4. Check the installed Python version using:

   `python --version`

5. Run the program using:

   `python project.py`

6. The Student Assignment Tracker menu will appear.
7. Enter a number between 1 and 7 to select an option.
8. Select option 7 to exit the program.

## 7. Required Libraries

The program uses the following Python standard libraries:

- **re:** Used for regular expression matching to validate course codes in the format AAA 1234.
- **datetime:** Used to check that assignment due dates follow the YYYY-MM-DD format and represent valid dates.

Both libraries are included with Python. No additional third-party packages are required.

## 8. Sample Inputs and Outputs

### Example 1: Adding an Assignment Successfully

**Sample input:**

- Assignment name: COMP2
- Course code: CCC 2222
- Due date: 2026-12-11

**Sample output:**

```text
Enter your choice (1-7): 1

Please enter your Assignment name: COMP2
Please enter your course code (Format: AAA 1234): CCC 2222
Please enter your due date (YYYY-MM-DD): 2026-12-11

Assignment added successfully!
```

### Example 2: Invalid Date Entry

**Sample input:**

```text
Please enter your due date (YYYY-MM-DD): 2026-15-40
```

**Sample output:**

```text
Invalid date. Please use YYYY-MM-DD.
Please enter your due date (YYYY-MM-DD):
```

## 9. Manual Testing and Validation

The program was tested manually to check that its functions work correctly and that invalid information is handled appropriately.

## 9. Manual Testing and Validation

The program was tested manually to ensure that its features work correctly and that invalid inputs are handled appropriately.

| Test ID | Feature                         | Input                               | Expected Output                                        | Actual Output                                      | Result |
|---------|---------------------------------|-------------------------------------|--------------------------------------------------------|----------------------------------------------------|--------|
| T01     | Add assignment                  | COMP2, CCC 2322, 2026-12-02         | Assignment added successfully                          | Assignment added successfully                      | Pass   |
| T02     | View assignments                | Select option 2                     | Assignment details displayed                           | Assignment details displayed                       | Pass   |
| T03     | Mark completed                  | COMP2                               | Status changes to completed                            | Assignment marked as completed                     | Pass   |
| T04     | Delete assignment               | COMP2                               | Assignment removed                                     | Assignment deleted successfully                    | Pass   |
| T05     | Search empty list               | Select option 5 with no assignments | No assignments message displayed                       | No Assignments Available                           | Pass   |
| T06     | View empty summary              | Select option 6 with no assignments | No assignments message displayed                       | No Assignments Available                           | Pass   |
| T07     | Empty assignment name           | Press Enter without a name          | Error message displayed                                | Error message displayed                            | Pass   |
| T08     | Invalid course code             | COM2                                | Invalid course code message                            | Invalid course code message                        | Pass   |
| T09     | Invalid date                    | 2026-15-40                          | Invalid date message                                   | Invalid date message                               | Pass   |
| T10     | Invalid menu selection          | 9                                   | Invalid option message                                 | Invalid option message                             | Pass   |
| T11     | Summary with pending assignment | One pending assignment              | assignment	Total: 1, Completed: 0, Pending: 1, Rate: 0% | Pending: 1, Rate: 0%	All values displayed correctly | Pass   |


Screenshots of the program outputs were captured during testing to provide evidence of the results.
Screenshots of the program's actual output will be included as supporting testing evidence.

Additional tests will be performed on the remaining features, including viewing assignments, marking assignments as completed, deleting assignments and viewing the summary.

## 10. Challenges and Lessons Learned

One challenge encountered during development was getting the main menu to display correctly and allow users to select an option. This required checking the placement of the `main()` function and making sure the correct Python file was being executed.

Another challenge was validating user input. Initially, the program accepted incorrectly formatted information. Regular expressions and date validation were introduced to ensure that course codes and due dates followed the required formats.

Through this project, I improved my understanding of Python functions, lists, dictionaries, loops, conditional statements and exception handling. I also learned the importance of testing a program, identifying errors and correcting them during development.

## 11. AI Assistance Disclosure and References

### AI Assistance Disclosure

**ChatGPT (OpenAI):**

ChatGPT was used during development to:

- Clarify Python programming concepts and explain functions, loops, lists and dictionaries.
- Provide debugging guidance when the program menu was not behaving as expected.
- Explain input validation, regular expressions and date validation.
- Provide code examples and corrections for different program functions, including a complete example program.

The suggestions were checked by running the program in PyCharm and testing different inputs and menu options.

The assistance received is disclosed here in accordance with the course's academic integrity requirements.

**Other AI Tools:**

No other ai tools were used to help us complete this assignment. 
### References

- University of Technology, Jamaica. CNS1001 Contemporary Programming – Project 2 Assignment Brief.
- Python Software Foundation. Python 3.14 Documentation. https://docs.python.org/3/

## 12. Declaration of Authorship

I declare that this work is our own, that any AI assistance is fully disclosed in this README, and that we can explain every part of the submitted code.

**Signed:** Antonio Rattery, Gareth Stuart, Zaleke Grandison, 

**Date:** Dec 4, 2026

## 13. Member Contribution Report

This is a group project.

Antonio was responsible for selecting the project idea, planning the program 
Gareth was responsible for developing its features
Zaleke tested the functions
identifying errors and preparing the project documentation.

AI assistance was used for programming explanations, debugging guidance and code examples, as disclosed in Section 11.

There were group 5 members involved in this project.