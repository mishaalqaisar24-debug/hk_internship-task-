def get_non_empty_input(prompt):
    """Ensures text inputs like name and roll number are not empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: This field cannot be empty. Please try again.")


def get_valid_marks(subject):
    """Collects and validates marks between 0 and 100 without crashing."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Error: Marks must be between 0 and 100.")
        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")


def calculate_grade_and_status(percentage):
    """Determines the letter grade and Pass/Fail status based on percentage."""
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
        grade = "Fail"

    status = "Pass" if percentage >= 50 else "Fail"
    return grade, status


def analyze_student():
    """Collects details for one student, calculates stats, and returns a record."""
    print("\n--- Enter Student Details ---")
    name = get_non_empty_input("Student Full Name: ")
    roll_no = get_non_empty_input("Student Roll Number: ")

    subjects = ["Mathematics", "Physics", "Chemistry", "English", "Computer Science"]
    marks_dict = {}

    print("\nEnter marks for 5 subjects (Maximum 100 each):")
    for subject in subjects:
        marks_dict[subject] = get_valid_marks(subject)

    total_marks = sum(marks_dict.values())
    max_total = len(subjects) * 100
    percentage = (total_marks / max_total) * 100
    average_marks = total_marks / len(subjects)

    highest_subject = max(marks_dict, key=marks_dict.get)
    lowest_subject = min(marks_dict, key=marks_dict.get)

    grade, status = calculate_grade_and_status(percentage)

    return {
        "name": name,
        "roll_no": roll_no,
        "marks": marks_dict,
        "total": total_marks,
        "max_total": max_total,
        "percentage": percentage,
        "average": average_marks,
        "highest_subject": highest_subject,
        "highest_score": marks_dict[highest_subject],
        "lowest_subject": lowest_subject,
        "lowest_score": marks_dict[lowest_subject],
        "grade": grade,
        "status": status,
    }


def display_student_report(student):
    """Prints a formatted academic result report for a single student."""
    print("\n" + "=" * 45)
    print("           STUDENT RESULT REPORT")
    print("=" * 45)
    print(f"Name        : {student['name']}")
    print(f"Roll Number : {student['roll_no']}")
    print("-" * 45)
    print("Subject-wise Marks:")
    for subject, score in student["marks"].items():
        print(f"  {subject:<18}: {score:>6.2f} / 100")
    print("-" * 45)
    print(f"Total Marks : {student['total']:.2f} / {student['max_total']}")
    print(f"Average     : {student['average']:.2f}")
    print(f"Percentage  : {student['percentage']:.2f}%")
    print(f"Grade       : {student['grade']}")
    print(f"Status      : {student['status']}")
    print("-" * 45)
    print(f"Highest Scoring Subject : {student['highest_subject']} ({student['highest_score']:.2f})")
    print(f"Lowest Scoring Subject  : {student['lowest_subject']} ({student['lowest_score']:.2f})")
    print("=" * 45)


def display_class_summary(students):
    """Generates and prints the class performance summary for multiple students."""
    if not students:
        return

    total_students = len(students)
    class_avg_percentage = sum(s["percentage"] for s in students) / total_students
    highest_student = max(students, key=lambda s: s["percentage"])
    lowest_student = min(students, key=lambda s: s["percentage"])

    print("\n" + "*" * 45)
    print("         CLASS PERFORMANCE SUMMARY")
    print("*" * 45)
    print(f"Total Students         : {total_students}")
    print(f"Class Average (%)      : {class_avg_percentage:.2f}%")
    print(f"Highest-Scoring Student: {highest_student['name']} ({highest_student['percentage']:.2f}%)")
    print(f"Lowest-Scoring Student : {lowest_student['name']} ({lowest_student['percentage']:.2f}%)")
    print("*" * 45)


def main():
    print("=============================================")
    print("   STUDENT MARKS ANALYSIS SYSTEM (TASK 2)")
    print("=============================================")

    students = []

    while True:
        student_record = analyze_student()
        display_student_report(student_record)
        students.append(student_record)

        choice = input("\nDo you want to enter another student? (y/n): ").strip().lower()
        if choice != "y":
            break

    if len(students) > 1:
        display_class_summary(students)
    else:
        print("\nProgram finished. Thank you!")


if __name__ == "__main__":
    main()