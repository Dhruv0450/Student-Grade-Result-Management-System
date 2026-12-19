# Student Grade & Result Management System

A simple command-line Python program that takes a student's details and marks in three subjects, validates the input, and generates a formatted result report with total, percentage, grade and pass/fail status.


---

## Features

- Accepts student name and roll number
- Takes marks (out of 100) for three subjects: Python, Mathematics, Computer Science
- Validates that every mark is between 0 and 100
- Calculates total marks and percentage
- Applies a per-subject pass rule (minimum 35 in every subject)
- Assigns a grade based on percentage
- Prints a clean, formatted student report with feedback

---

## Concepts Practiced

- `input()` and type conversion with `float()`
- Arithmetic operations
- Conditional logic: `if` / `elif` / `else`
- Logical operators (`and`, `or`) and nested conditions
- Input validation
- f-strings and number formatting (`:.2f`)
- Formatted console output

---

## Grading Criteria

**Pass condition:** the student must score **35 or more in every subject**. Failing any one subject results in **FAIL** (Grade F).

If the student passes, the grade is based on the overall percentage:

| Percentage | Grade |
|------------|-------|
| 90 and above | A+ |
| 80 – 89.99 | A |
| 70 – 79.99 | B |
| 60 – 69.99 | C |
| 50 – 59.99 | D |
| Below 50 | E |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python student_result_management.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

---

## Sample Output

**Input**

```
Enter student name: Rahul Sharma
Enter roll number: 101

Enter marks out of 100:
Python: 85
Mathematics: 78
Computer Science: 92
```

**Output**

```
=============================================
              STUDENT REPORT
=============================================
Student Name : Rahul Sharma
Roll Number  : 101
---------------------------------------------
Python          : 85.0/100
Mathematics     : 78.0/100
Computer Science: 92.0/100
---------------------------------------------
Total Marks : 255.0/300
Percentage  : 85.00%
Grade       : A
Result      : PASS
=============================================
          RESULT GENERATED
=============================================
Congratulations! You passed the examination.
```

**Invalid input example**

```
ERROR: Marks must be between 0 and 100.
```

---

## 🚀 Possible Improvements

- Re-prompt the user on invalid marks instead of exiting
- Handle non-numeric input with `try` / `except`
- Support a variable number of subjects using lists and loops
- Store multiple students' results using functions and dictionaries
- Save reports to a file (CSV or text)

---

## Tech

- **Language:** Python 3
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

If you found this useful, consider giving the repo a star!
