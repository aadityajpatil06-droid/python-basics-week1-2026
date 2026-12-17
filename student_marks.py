# Week 1 Python Basics - Student Marks and Grade Calculator
# This program accepts marks in five subjects (out of 100 each),
# calculates total marks and percentage, and displays a grade.

print("=== Student Marks and Grade Calculator ===")
print("Enter marks out of 100 for five subjects:")

# Accept marks for five subjects from the user
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
subject4 = float(input("Enter marks for Subject 4: "))
subject5 = float(input("Enter marks for Subject 5: "))

# Calculate total marks and percentage (maximum marks = 500)
total_marks = subject1 + subject2 + subject3 + subject4 + subject5
max_marks = 500
percentage = (total_marks / max_marks) * 100

# Determine the grade using if-elif-else statements
if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

# Display the calculated results
print("\n=== Result Summary ===")
print("Total Marks:", total_marks, "/", max_marks)
print(f"Percentage: {percentage:.2f}%")
print("Grade:", grade)
