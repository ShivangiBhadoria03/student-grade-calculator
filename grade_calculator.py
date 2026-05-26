
def get_letter_grade(average):
    """Convert numerical average to letter grade."""
    if average >= 90:
        return "A+"
    elif average >= 85:
        return "A"
    elif average >= 80:
        return "A-"
    elif average >= 77:
        return "B+"
    elif average >= 73:
        return "B"
    elif average >= 70:
        return "B-"
    elif average >= 67:
        return "C+"
    elif average >= 63:
        return "C"
    elif average >= 60:
        return "C-"
    elif average >= 57:
        return "D+"
    elif average >= 53:
        return "D"
    elif average >= 50:
        return "D-"
    else:
        return "F"


def add_student(students):
    """Add a new student and their grades."""
    name = input("\nEnter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    grades = []
    print(f"Enter grades for {name} (type 'done' when finished):")

    while True:
        entry = input("  Enter grade (0-100): ").strip()
        if entry.lower() == "done":
            break
        try:
            grade = float(entry)
            if 0 <= grade <= 100:
                grades.append(grade)
            else:
                print("  Grade must be between 0 and 100.")
        except ValueError:
            print("  Invalid input. Please enter a number or 'done'.")

    if not grades:
        print("No grades entered. Student not added.")
        return

    students[name] = grades
    avg = sum(grades) / len(grades)
    print(f"\n✓ {name} added. Average: {avg:.2f} ({get_letter_grade(avg)})")


def view_all_students(students):
    """Display all students and their grade summaries."""
    if not students:
        print("\nNo students recorded yet.")
        return

    print("\n" + "=" * 55)
    print(f"{'NAME':<20} {'AVERAGE':>8} {'GRADE':>7} {'# GRADES':>10}")
    print("=" * 55)

    for name, grades in students.items():
        avg = sum(grades) / len(grades)
        letter = get_letter_grade(avg)
        print(f"{name:<20} {avg:>8.2f} {letter:>7} {len(grades):>10}")

    print("=" * 55)


def class_summary(students):
    """Show overall class statistics."""
    if not students:
        print("\nNo students recorded yet.")
        return

    all_averages = [sum(g) / len(g) for g in students.values()]
    class_avg = sum(all_averages) / len(all_averages)
    highest = max(all_averages)
    lowest = min(all_averages)

    top_student = max(students, key=lambda n: sum(students[n]) / len(students[n]))
    low_student = min(students, key=lambda n: sum(students[n]) / len(students[n]))

    print("\n--- Class Summary ---")
    print(f"Total Students : {len(students)}")
    print(f"Class Average  : {class_avg:.2f} ({get_letter_grade(class_avg)})")
    print(f"Highest Average: {highest:.2f} ({top_student})")
    print(f"Lowest Average : {lowest:.2f} ({low_student})")


def view_student_detail(students):
    """View detailed grades for a specific student."""
    if not students:
        print("\nNo students recorded yet.")
        return

    name = input("\nEnter student name to view: ").strip()
    if name not in students:
        print(f"Student '{name}' not found.")
        return

    grades = students[name]
    avg = sum(grades) / len(grades)
    print(f"\n--- {name}'s Grades ---")
    for i, grade in enumerate(grades, 1):
        print(f"  Assignment {i}: {grade:.1f}")
    print(f"  Average     : {avg:.2f} ({get_letter_grade(avg)})")
    print(f"  Highest     : {max(grades):.1f}")
    print(f"  Lowest      : {min(grades):.1f}")


def main():
    students = {}
    print("========================================")
    print("      Student Grade Calculator")
    print("========================================")

    while True:
        print("\nMenu:")
        print("  1. Add a student")
        print("  2. View all students")
        print("  3. View student detail")
        print("  4. Class summary")
        print("  5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            view_student_detail(students)
        elif choice == "4":
            class_summary(students)
        elif choice == "5":
            print("\nThank you & Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
