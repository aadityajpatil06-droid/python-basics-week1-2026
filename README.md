# Week 1 Python Basics Internship Assignment

A beginner-friendly Python project covering core Week 1 Python fundamentals: variables, data types, user input, arithmetic operations, and `if-elif-else` conditional statements.

## Project Structure

```text
week1-python-basics/
├── python_intro.py     # Displays the ~100-word Python introduction and official tutorial link
├── calculator.py       # Basic calculator supporting +, -, *, / with error handling
├── student_marks.py    # Calculates total marks, percentage, and grade for 5 subjects
└── README.md           # Project details and instructions to run each program
```

## 1. Python Introduction

In Python, **variables** are named containers used to store information in memory so programs can reuse and update values easily. Every value has a **data type** that defines what kind of data it holds and how it behaves. Common built-in data types include integers (`int`) for whole numbers, floating-point numbers (`float`) for decimals, strings (`str`) for text, and booleans (`bool`) for `True` or `False` values. **If-else statements** let a program make decisions by checking conditions. If a condition evaluates to `True`, Python runs the `if` block; otherwise, it runs the `else` (or `elif`) block to handle alternative outcomes.

Official Python Tutorial: https://docs.python.org/3/tutorial/

## Prerequisites

- Python 3 installed on your system (no external libraries required).

## How to Run Each Program

Open a terminal or command prompt in the `week1-python-basics` folder and run any of the programs below:

### 1. Python Introduction
```bash
python python_intro.py
```

### 2. Calculator Program
```bash
python calculator.py
```
- Enter two numbers and choose an operator (`+`, `-`, `*`, `/`).
- Displays an error message for division by zero or invalid operators.

### 3. Student Marks Program
```bash
python student_marks.py
```
- Enter marks (out of 100) for five subjects.
- Displays total marks (out of 500), percentage, and grade using the scale below:
  - **A**: 90% and above
  - **B**: 75% – 89.99%
  - **C**: 60% – 74.99%
  - **D**: 40% – 59.99%
  - **Fail**: Below 40%
