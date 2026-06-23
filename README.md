# 🎓 Grade Calculator

A beginner-friendly Python project that calculates student grades based on marks entered by the user and provides personalized encouraging feedback. This project demonstrates fundamental Python programming concepts including conditional statements, loops, functions, input validation, and exception handling.

---

## 📌 Project Overview

The Grade Calculator is a console-based Python application that:

* Accepts a student's name and marks as input.
* Validates user input to ensure marks are between 0 and 100.
* Assigns grades based on predefined grading criteria.
* Displays motivational feedback according to the student's performance.
* Handles invalid inputs gracefully using exception handling.

This project was developed as part of Python learning focused on decision-making, loops, and functions.

---

## 🎯 Objectives

* Understand and implement conditional statements (`if`, `elif`, `else`).
* Practice creating reusable functions.
* Learn input validation techniques.
* Implement loops for repeated user interaction.
* Handle runtime errors using exception handling.
* Build a complete Python application following good coding practices.

---

## 🛠️ Technologies Used

| Technology | Purpose              |
| ---------- | -------------------- |
| Python 3.x | Programming Language |
| Git        | Version Control      |
| GitHub     | Repository Hosting   |

No external libraries are required.

---

## 📂 Project Structure

```text
grade-calculator/
│
├── README.md
├── grade_calculator.py
├── test_cases.txt
│
└── screenshots/
    ├── valid_input.png
    ├── invalid_marks.png
    ├── invalid_text.png
    └── grade_output.png
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/ayushsankhyan/grade-calculator.git
```

### 2. Navigate to the Project Directory

```bash
cd grade-calculator
```

### 3. Run the Program

```bash
python grade_calculator.py
```

---

## 🚀 Features

* Student name input
* Marks input validation
* Grade calculation
* Encouraging feedback messages
* Error handling
* User-friendly console interface
* Modular code using functions

---

## 📊 Grading Logic

| Marks Range | Grade |
| ----------- | ----- |
| 90 – 100    | A     |
| 80 – 89     | B     |
| 70 – 79     | C     |
| 60 – 69     | D     |
| 0 – 59      | F     |

---

## 🧠 Functions Used

### 1. calculate_grade(marks)

Determines the grade based on student marks.

```python
def calculate_grade(marks):
```

**Input:** Integer marks

**Output:** Grade (A, B, C, D, or F)

---

### 2. get_message(grade)

Returns an encouraging message corresponding to the grade.

```python
def get_message(grade):
```

**Input:** Grade

**Output:** Motivational feedback message

---

## 🔄 Input Validation

The program validates marks using a `while` loop.

### Validation Rules

* Marks must be numeric.
* Marks must be between 0 and 100.
* Invalid inputs prompt the user again.

Example:

```python
while True:
    try:
        marks = int(input("Enter Marks (0-100): "))

        if 0 <= marks <= 100:
            break

        print("Marks must be between 0 and 100")

    except ValueError:
        print("Please enter numeric values only")
```

---

## 🏗️ Program Flow

```text
Start
  │
  ▼
Get Student Name
  │
  ▼
Get Student Marks
  │
  ▼
Validate Input
  │
  ▼
Calculate Grade
  │
  ▼
Generate Feedback Message
  │
  ▼
Display Result
  │
  ▼
End
```

---

## 📷 Screenshots

### Valid Input

Shows successful grade calculation.

### Invalid Marks

Demonstrates validation when marks exceed 100.

### Invalid Text Input

Shows handling of non-numeric inputs.

### Final Result

Displays student name, marks, grade, and feedback message.

---

## 🧪 Testing Evidence

### Test Case 1

**Input**

```text
Priya
95
```

**Expected Output**

```text
Grade: A
Excellent Work! Keep shining!
```

---

### Test Case 2

**Input**

```text
Rahul
85
```

**Expected Output**

```text
Grade: B
Very Good! Keep it up!
```

---

### Test Case 3

**Input**

```text
Aman
75
```

**Expected Output**

```text
Grade: C
Good Effort! Keep learning!
```

---

### Test Case 4

**Input**

```text
Neha
65
```

**Expected Output**

```text
Grade: D
You can do better! Keep practicing!
```

---

### Test Case 5

**Input**

```text
Arjun
45
```

**Expected Output**

```text
Grade: F
Never give up! Success comes with practice!
```

---

### Test Case 6

**Input**

```text
120
```

**Expected Output**

```text
Marks must be between 0 and 100
```

---

### Test Case 7

**Input**

```text
abc
```

**Expected Output**

```text
Please enter numeric values only
```

---

## 💡 Concepts Demonstrated

* Variables
* User Input
* Conditional Statements
* Loops
* Functions
* Exception Handling
* Input Validation
* Program Structure
* Git and GitHub Workflow

---

## 🔮 Future Enhancements

Possible improvements for future versions:

* Multiple subject support
* Percentage calculator
* GPA calculator
* File storage for student records
* Tkinter GUI version
* Database integration using SQLite
* Web application using Flask

---

## 👨‍💻 Author

**Ayush Sharma**

BE CSE (Hons) – Artificial Intelligence & Machine Learning

Chandigarh University

### Research Publication

**Social Media Emotion Classification**

Presented at STAI 2026 Conference

### GitHub

https://github.com/ayushsankhyan

---

## ⭐ Acknowledgements

This project was created as part of Python programming practice focused on learning decision-making, loops, functions, validation, and exception handling.

If you found this project useful, consider giving it a ⭐ on GitHub.
