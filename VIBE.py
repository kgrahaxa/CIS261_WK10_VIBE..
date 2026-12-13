#Khristina Graham
#CIS261
#WK10 VIBE Coding 

"""Student Grade Calculator using a list of student dictionaries (Option A)."""

import sys
import math
from pathlib import Path


DATA_FILE = Path("student_grades.txt")
STUDENT_KEYS = ("name", "id", "test1", "test2", "test3", "average", "grade")


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return a letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(file_path=DATA_FILE):
    """Load student records, skipping malformed lines with a clear warning."""
    students = []
    try:
        with file_path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != len(STUDENT_KEYS):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    name, student_id = fields[:2]
                    test1, test2, test3 = map(float, fields[2:5])
                    saved_average = float(fields[5])
                    scores = (test1, test2, test3)
                    if (
                        not name
                        or not student_id
                        or fields[6] not in {"A", "B", "C", "D", "F"}
                        or not math.isfinite(saved_average)
                        or any(
                            not math.isfinite(score) or score < 0 or score > 100
                            for score in scores
                        )
                    ):
                        raise ValueError
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        return students
    except OSError as error:
        print(f"Could not load {file_path}: {error}")
    return students


def save_students(students, file_path=DATA_FILE):
    """Save all student records in the required pipe-delimited format."""
    try:
        with file_path.open("w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save {file_path}: {error}")
        return False
    return True


def prompt_score(test_number):
    """Prompt until a valid test score from 0 to 100 is entered."""
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student(students):
    """Prompt for a student and append the calculated record."""
    while True:
        name = input("Enter student name: ").strip()
        if name and "|" not in name:
            break
        print("Name must not be empty or contain the | character.")

    while True:
        student_id = input("Enter student ID: ").strip()
        if student_id and "|" not in student_id:
            break
        print("Student ID must not be empty or contain the | character.")

    test1 = prompt_score(1)
    test2 = prompt_score(2)
    test3 = prompt_score(3)
    average = calculate_average(test1, test2, test3)
    students.append(
        {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": calculate_grade(average),
        }
    )
    print(f"Added {name} with an average of {average:.2f} ({calculate_grade(average)}).")


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    print(
        f"{'Name':<22} {'Student ID':<14} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>7}"
    )
    print("-" * 82)
    for student in students:
        print(
            f"{student['name']:<22} {student['id']:<14} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>7}"
        )


def display_class_statistics(students):
    """Display the highest, lowest, and overall class averages."""
    if not students:
        print("Class statistics are unavailable: no student records.")
        return

    averages = [student["average"] for student in students]
    print(f"Highest average: {max(averages):.2f}")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")


def search_student(students):
    """Search for and display all students matching a name, ignoring case."""
    name = input("Enter the student name to search for: ").strip().casefold()
    if not name:
        print("Please enter a name to search for.")
        return
    matches = [
        student for student in students
        if name in student["name"].casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No students found matching '{name}'.")


def read_menu_choice():
    """Read one menu key, treating a physical Escape key as the exit command."""
    print(
        "\n1) Add student  2) Display students  3) Class statistics  "
        "4) Search by name  (ESC) Exit"
    )
    if not sys.stdin.isatty():
        choice = input("Select an option (or type ESC to exit): ").strip()
        return "\x1b" if choice.casefold() in {"esc", "escape"} else choice

    if sys.platform == "win32":
        import msvcrt

        choice = msvcrt.getwch()
    else:
        import termios
        import tty

        file_descriptor = sys.stdin.fileno()
        previous_settings = termios.tcgetattr(file_descriptor)
        try:
            tty.setraw(file_descriptor)
            choice = sys.stdin.read(1)
        finally:
            termios.tcsetattr(
                file_descriptor, termios.TCSADRAIN, previous_settings
            )
    print("ESC" if choice == "\x1b" else choice)
    return choice


def main():
    """Load saved records and run the calculator menu until Escape is pressed."""
    students = load_students()
    if students:
        print(f"Loaded {len(students)} student record(s) from {DATA_FILE}.")
    else:
        print("No saved student records found. Starting with an empty class.")

    while True:
        choice = read_menu_choice()
        if choice == "\x1b":
            if save_students(students):
                print("Student records saved. Goodbye!")
            else:
                print("Goodbye.")
            break
        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_student(students)
        else:
            print("Invalid option. Choose 1, 2, 3, 4, or press ESC.")


if __name__ == "__main__":
    main()
inal 