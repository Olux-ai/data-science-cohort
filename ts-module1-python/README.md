# Gradebook CLI

A command-line Python program that processes student scores from a CSV file, calculates class statistics, assigns letter grades, and generates a sorted summary report. Built for **Module 01: Python for Data Science** at TS Academy.

## Overview

`gradebook.py` takes a `.csv` file as a command-line argument, validates the input, skips any rows with invalid scores without crashing, computes the class **mean**, **median**, **highest**, and **lowest** scores using Python's built-in `statistics` module, and exports a ranked report to `report.txt`.

## Features

- **CSV parsing:** Reads student records as dictionaries via `csv.DictReader`.
- **Input & error handling:** Exits cleanly with clear error messages for:
  - Missing or extra command-line arguments
  - Non-`.csv` file extensions
  - Files that do not exist
- **Fault-tolerant scoring:** Uses `try / except ValueError` to catch non-numeric scores, prints a warning, and skips the row.
- **Automated grading:** Assigns letter grades based on score:
  | Grade | Score Range |
  | :---: | :---------: |
  | **A** | 90+         |
  | **B** | 80–89       |
  | **C** | 70–79       |
  | **D** | 60–69       |
  | **F** | Below 60    |
- **Class statistics:** Outputs student count, mean, median, highest scorer, and lowest scorer.
- **Report generation:** Writes `report.txt` sorted from highest score to lowest.

## Project Structure

```text
gradebook/
├── gradebook.py      # Main CLI program
├── students.csv      # Sample student data
├── report.txt        # Generated output report
└── README.md         # Documentation