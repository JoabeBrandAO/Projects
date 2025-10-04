"""
Enhanced School Grade Calculator.

This system allows the user to:
1. Add grades for a student.
2. Calculate the average of the grades.
3. Determine the student's status (approved/failed).
4. Display a detailed final report.

It uses conditional structures, loops, and functions for better code organization
and more robust error handling.
"""

def calculate_average(grades: list) -> float:
    """
    Calculates the average of a list of grades.

    Args:
        grades: A list of numbers (grades).

    Returns:
        The average of the grades. Returns 0.0 if the list is empty to prevent ZeroDivisionError.
    """
    if not grades:
        return 0.0
    return sum(grades) / len(grades)

def determine_status(average: float, passing_average: float = 7.0) -> str:
    """
    Determines if the student is "Approved" or "Failed" based on the average.

    Args:
        average: The student's grade average.
        passing_average: The minimum average for approval (default is 7.0).

    Returns:
        A string indicating the student's status ("Approved" or "Failed").
    """
    if average >= passing_average:
        return "Approved"
    else:
        return "Failed"

def add_grades(current_grades: list) -> list:
    """
    Allows the user to input grades, validating the input and handling errors.

    Args:
        current_grades: The list of existing grades for the student.

    Returns:
        The updated list of grades with new entries.
    """
    print("\n--- Add Grades ---")
    while True:
        entry = input("Enter a grade (0-10) or 'done' to finish: ").strip().lower()

        if entry == 'done':
            break

        try:
            grade = float(entry)
            if 0 <= grade <= 10:
                current_grades.append(grade)
                print(f"Grade {grade} added successfully.")
            else:
                print("Error: Grade must be between 0 and 10.")
        except ValueError:
            print("Error: Invalid input. Please enter a number or 'done'.")
    return current_grades

def display_report(grades: list, passing_average: float = 7.0):
    """
    Displays a final report with the student's grades, average, and status.

    Args:
        grades: The student's list of grades.
        passing_average: The minimum average for approval.
    """
    print("\n--- Final Report ---")
    if not grades:
        print("No grades have been entered for this student.")
        return

    average = calculate_average(grades)
    status = determine_status(average, passing_average)

    print(f"Grades entered: {grades}")
    print(f"Student's Average: {average:.2f}") # Formats average to 2 decimal places
    print(f"Student's Status: {status}")
    if status == "Failed" and average < passing_average:
        points_to_pass = passing_average - average
        print(f"Missing {points_to_pass:.2f} points for approval.")

def main_menu():
    """
    Presents the main menu and manages user options.
    """
    print("Welcome to the School Grade Calculator!")
    student_grades = []
    passing_average_config = 7.0 # Can be configured elsewhere or asked to the user

    while True:
        print("\n--- Menu ---")
        print("1. Add Grades")
        print("2. View Final Report")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            student_grades = add_grades(student_grades)
        elif choice == '2':
            display_report(student_grades, passing_average_config)
        elif choice == '3':
            print("Thank you for using the grade calculator. See you soon!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")

# Run the program
if __name__ == "__main__":
    main_menu()