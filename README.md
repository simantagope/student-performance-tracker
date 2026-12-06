# Student Performance Tracker

A simple beginner-friendly command-line project written in Python. It lets a user enter a student's name and subject marks, then calculates a performance summary.

## Features
- Accepts student details and marks at runtime.
- Calculates total marks and average percentage.
- Assigns a simple grade (A+ to F).
- Shows Pass or Needs Improvement based on the demo pass rule.
- Includes input validation and unit tests.
- Does not need an external dataset or third-party packages.

## Requirements
- Python 3.9 or newer
- No additional packages required

## Run the project
Open a terminal in this folder and run:

```bash
python src/main.py
```

Enter the student's name, number of subjects, and marks when prompted.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
student_performance_tracker/
├── src/
│   ├── __init__.py
│   ├── tracker.py
│   └── main.py
├── tests/
│   └── test_tracker.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Grading rules used in this demonstration
- A+: average 90 or above
- A: average 80–89.99
- B: average 70–79.99
- C: average 60–69.99
- D: average 50–59.99
- F: average below 50

The program labels a student "Pass" only if every subject mark is at least 35; otherwise it shows "Needs Improvement". These are simple example rules and can be adjusted to match an institution's official grading policy.

## Note
This is a small educational program. It stores no records permanently; entered marks are processed for the current run only.
