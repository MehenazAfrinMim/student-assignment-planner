# student-assignment-planner

Student Assignment Planner - CS 2450 Software Engineering Project





\# Smart Student Assignment Planner



\## Project Description

The Smart Student Assignment Planner helps students organize assignments and receive warnings when assignments remain incomplete.



\## Implemented Core Use Case

Receive an Incomplete Assignment Warning.



The prototype:

\- Sets a warning time.

\- Checks whether an assignment is completed.

\- Sends a warning when an assignment is incomplete.

\- Records successful, failed, or skipped notifications.



\## Project Structure

\- `web-client/` – User interface component.

\- `assignment-catalog-service/` – Assignment and course management.

\- `student-work-service/` – Student assignment completion.

\- `reminder-service/` – Reminder and notification workflow.

\- `planner-data-store/` – Data storage component.

\- `tests/` – Automated unit tests.

\- `docs/` – Project documentation.



\## Requirements

\- Python 3.13 or compatible Python 3 version.



\## How to Run

1\. Open Command Prompt in the project root folder.

2\. Run:



&#x20;  `py reminder-service/main.py`



\## How to Run Tests

From the project root folder, run:



`py -m unittest discover -s tests -v`



\## Current Implementation

The incomplete assignment warning workflow is implemented and tested. Other planned features, including the web interface, teacher assignment creation, and persistent data storage, are not yet implemented.



