def calculate_grade(marks):
    """
    Calculates grade based on marks.
    """

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 60:
        return "D"

    else:
        return "F"


def get_message(grade):
    """
    Returns encouraging message based on grade.
    """

    if grade == "A":
        return "Excellent Work! Keep shining! 🌟"

    elif grade == "B":
        return "Very Good! Keep it up! 👍"

    elif grade == "C":
        return "Good Effort! Keep learning! 📚"

    elif grade == "D":
        return "You can do better! Keep practicing! 💪"

    else:
        return "Never give up! Success comes with practice! 🚀"


print("=" * 50)
print("STUDENT GRADE CALCULATOR")
print("=" * 50)

student_name = input("Enter Student Name: ")

while True:

    try:
        marks = int(input("Enter Marks (0-100): "))

        if 0 <= marks <= 100:
            break

        print("Marks must be between 0 and 100.")

    except ValueError:
        print("Please enter numeric values only.")

grade = calculate_grade(marks)
message = get_message(grade)

print("\n" + "=" * 50)
print(f"RESULT FOR {student_name.upper()}")
print("=" * 50)

print(f"Marks : {marks}/100")
print(f"Grade : {grade}")
print(f"Message : {message}")

print("=" * 50)