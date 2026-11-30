

\# Assignment 4 – Implementation Report

\## Smart Student Assignment Planner



\### 1. Implemented Core Use Case



The implemented use case is Receive an Incomplete Assignment Warning.



The prototype supports the following main flow:

1\. Create a student assignment.

2\. Set a warning time.

3\. Check whether the assignment is completed.

4\. Send a warning if the assignment is incomplete.

5\. Record the notification status.



The prototype also handles two alternative outcomes:

\- If the assignment is already completed, the warning is skipped.

\- If the notification service is unavailable, the failure is recorded.



\### 2. Traceability Table



| Functional Requirement | Implementation / Code |

|---|---|

| FR-1 Assignment Organization | Not yet implemented |

| FR-2 Assignment Completion | `student-work-service/student\_assignment.py` – `markCompleted()`, `markIncomplete()`, `isCompleted()` |

| FR-3 Reminder Settings | `reminder-service/reminder.py` – `setWarningTime()` |

| FR-4 Incomplete Assignment Warning | `reminder-service/reminder.py` – `trigger()`, `checkAssignmentStatus()`; `notification\_service.py` – `deliverWarning()`; `notification\_record.py` – `recordSent()`, `recordFailure()`, `recordSkipped()` |

| FR-5 Teacher Assignment Creation | Not yet implemented |

| FR-6 Important Events | Not yet implemented |

| FR-7 Student Personal Tasks | Not yet implemented |




\### 3. Testing

Seven automated unit tests were executed successfully:

- Incomplete assignment triggers a warning check.
- Completed assignment skips the warning.
- Triggering without a warning time raises an error.
- Invalid warning-time input raises an error.
- Successful notification status is recorded.
- Failed notification status is recorded.
- Skipped notification status is recorded.

The main workflow, notification failure, and completed-assignment scenarios were also tested manually.



\### 4. Known Limitations



The current prototype focuses on the incomplete assignment warning use case. The web interface, teacher features, important events, personal tasks, and persistent database storage are not yet implemented. The notification service is simulated for testing.



\### 5. AI Use



AI assistance was used to help develop the Python classes, organize the project files, and write automated tests. I reviewed the generated code, made changes when needed, and ran the prototype and unit tests to verify the results.



\### 6. One Bug and Its Fix



One issue occurred when Python files were saved with an extra `.txt` extension by Windows Notepad. Python could not find the files when running the program. I identified the problem by checking the directory contents and renamed the files to their correct `.py` extensions. After correcting the filenames, the prototype ran successfully.



