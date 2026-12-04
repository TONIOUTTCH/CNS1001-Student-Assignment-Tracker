# CNS1001 Project 2 — Manual Testing Report

**Project:** Student Assignment Tracker  
**Group:** 6  
**Evidence reviewed:** 32 screenshots supplied by the group (2–3 December 2026)

## Testing approach

Our group ran the program and entered normal, invalid and empty inputs. The screenshots were reviewed to identify the feature being exercised and the output displayed. The tests below report only what is visible in that evidence. A screenshot showing a message is not treated as proof of an unshown behaviour.

## Manual test results

| Test | What was tested / input shown | Expected result | Actual result shown in evidence | Result |
|---|---|---|---|---|
| T01 | Add an assignment using a name, course code and due date (e.g. `COMP1`, `COM 2222`, `2026-12-1`) | Assignment details are accepted and the program confirms the addition | Assignment details were displayed and the program showed its success/received message | PASS — add flow shown |
| T02 | Submit an empty assignment name | Program rejects the blank name and asks again | `Assignment name cannot be empty. Try again.` was displayed | PASS |
| T03 | Enter an invalid course code, then a correctly formatted code | Invalid course code is rejected; valid format is accepted | `invalid course code. Use the format AAA 1234.` appeared; a formatted code was then accepted | PASS |
| T04 | Enter invalid dates such as `hello`, `04-12-2026` and an out-of-range date, then a valid `YYYY-MM-DD` date | Invalid dates are rejected; a valid date is accepted | `Invalid date. Please use YYYY-MM-DD.` appeared for invalid entries; the program then accepted a date and added the assignment | PASS — date validation shown |
| T05 | Select invalid menu options `9` and `8` | Program displays an invalid-option message and returns to the menu | `Invalid option. Please try again.` appeared | PASS |
| T06 | View the assignment list after adding an assignment | Saved assignment details and status are displayed | Assignment name, course, due date and `pending` status were displayed | PASS |
| T07 | Mark an existing assignment (`COMP2`) as completed | Matching assignment status changes to completed | `Assignment marked as completed!` appeared | PASS |
| T08 | Delete an existing assignment (`COMP2`) | Matching assignment is removed | `Assignment deleted successfully!` appeared | PASS |
| T09 | Use Search Assignments when the assignment list is empty | Program reports that there are no assignments available | `No Assignments Available.` appeared | PASS — empty-list handling only |
| T10 | View Summary when the list is empty | Program reports that there are no assignments available | `No Assignments Available.` appeared | PASS — empty-list handling only |
| T11 | View Summary with one pending assignment | Summary should show total 1, completed 0, pending 1 and completion 0% | Screenshot showed Total Assignments: 1; Completed: 0; Pending: 1; Completion Rate: 0.0% | PASS |

## Test coverage note

The evidence covers more than five manual tests, including multiple invalid-input tests and empty-input/empty-list tests. It demonstrates the add, view, mark-completed, delete, menu validation, course-code validation, date validation and summary functions.


## Evidence index

All original screenshots are included in `Evidence/`. Relevant examples include:

- `image(20261202-174439).png` — empty assignment name rejected.
- `image(20261202-175145).png` — invalid menu choices and invalid date inputs.
- `image(20261203-052248).png` — invalid course code/date prompts and assignment viewing.
- `image(20261203-052310).png` — marking an assignment completed.
- `image(20261203-052338).png` — successful deletion.
- `image(20261203-054634).png` — search and summary with no assignments available.
- `image(20261203-055656).png` — summary with one pending assignment.

## Conclusion

The  screenshots provide evidence that the main assignment operations and several input-validation paths were exercised successfully. The successful-search case remains to be demonstrated.
