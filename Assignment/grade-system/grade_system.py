try:
    # Ask the user to enter a mark
    mark = float(input("Enter your mark (0-100): "))

    # Check whether the mark is within the valid range
    if mark < 0 or mark > 100:
        print("Invalid mark. Please enter a number between 0 and 100.")

    # Determine the grade
    elif mark >= 90:
        print("Grade: A")

    elif mark >= 80:
        print("Grade: B")

    elif mark >= 70:
        print("Grade: C")

    elif mark >= 60:
        print("Grade: D")

    else:
        print("Grade: E")

# Handle input that is not a number
except ValueError:
    print("Invalid input. Please enter a number between 0 and 100.")