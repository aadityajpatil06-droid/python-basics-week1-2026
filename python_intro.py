# Week 1 Python Basics - Python Introduction
# This program displays a brief introduction to Python variables,
# data types, and if-else statements, along with the official tutorial link.

# Store the introduction text in a multi-line string variable
intro_text = (
    "In Python, variables are named containers used to store information in memory "
    "so programs can reuse and update values easily. Every value has a data type "
    "that defines what kind of data it holds and how it behaves. Common built-in "
    "data types include integers (int) for whole numbers, floating-point numbers "
    "(float) for decimals, strings (str) for text, and booleans (bool) for True "
    "or False values. If-else statements let a program make decisions by checking "
    "conditions. If a condition evaluates to True, Python runs the if block; "
    "otherwise, it runs the else (or elif) block to handle alternative outcomes."
)

# Store the official Python tutorial URL in a string variable
tutorial_link = "https://docs.python.org/3/tutorial/"

# Display the introduction and tutorial link to the user
print("=== Python Basics Introduction ===")
print()
print(intro_text)
print()
print("Official Python Tutorial:", tutorial_link)
