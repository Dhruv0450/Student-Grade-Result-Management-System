
# Student Grade & Result Management System

print("=" * 45)
print("       STUDENT RESULT MANAGEMENT SYSTEM")
print("=" * 45)

# Taking student information
name = input("\nEnter student name: ")
roll_number = input("Enter roll number: ")

# Taking subject marks
print("\nEnter marks out of 100:")

python_marks = float(input("Python: "))
math_marks = float(input("Mathematics: "))
computer_marks = float(input("Computer Science: "))

# Calculating total and percentage
total_marks = python_marks + math_marks + computer_marks
percentage = total_marks / 3

# Checking whether marks are valid
if (python_marks < 0 or python_marks > 100 or
    math_marks < 0 or math_marks > 100 or
    computer_marks < 0 or computer_marks > 100):

    print("\nERROR: Marks must be between 0 and 100.")

else:

    # Checking pass or fail
    if (python_marks >= 35 and
        math_marks >= 35 and
        computer_marks >= 35):

        result = "PASS"

        # Assigning grade
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "E"

    else:
        result = "FAIL"
        grade = "F"

    # Displaying student result
    print("\n" + "=" * 45)
    print("              STUDENT REPORT")
    print("=" * 45)

    print(f"Student Name : {name}")
    print(f"Roll Number  : {roll_number}")

    print("-" * 45)

    print(f"Python          : {python_marks}/100")
    print(f"Mathematics     : {math_marks}/100")
    print(f"Computer Science: {computer_marks}/100")

    print("-" * 45)

    print(f"Total Marks : {total_marks}/300")
    print(f"Percentage  : {percentage:.2f}%")
    print(f"Grade       : {grade}")
    print(f"Result      : {result}")

    print("=" * 45)
    print("          RESULT GENERATED")
    print("=" * 45)

    # Additional feedback
    if result == "PASS":
        print("Congratulations! You passed the examination.")
    else:
        print("You need to improve your performance.")
