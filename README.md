# Lab 1 - Grade Evaluator & Archiver

## Author
Ezra Prince Situma

## Project Description
This project reads student grades from a CSV file, validates the data, calculates the final grade and GPA, determines pass/fail status, and identifies formative assignments eligible for resubmission.

The project also includes a Bash script that archives the grades file, creates a new empty grades.csv file, and logs every archive operation.

## Files

- grade-evaluator.py
- organizer.sh
- grades.csv
- README.md

## How to Run the Python Program

```bash
python grade-evaluator.py
```

When prompted, enter:

```
grades.csv
```

## How to Run the Bash Script

```bash
chmod +x organizer.sh
./organizer.sh
```

## Features

- Grade validation
- Weight validation
- GPA calculation
- Pass/Fail determination
- Resubmission identification
- CSV archiving
- Logging of archive operations