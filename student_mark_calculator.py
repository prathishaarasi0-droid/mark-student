# student_mark_calculator.py
# Calculates total, average, percentage, marks lost, and grade using +, -, *, /

MAX_MARKS_PER_SUBJECT = 100


def get_marks(subjects):
    """Ask the user for marks in each subject (0 to 100)."""
    marks = {}
    for subject in subjects:
        while True:
            try:
                value = float(input(f"Enter marks for {subject} (0-{MAX_MARKS_PER_SUBJECT}): "))
                if 0 <= value <= MAX_MARKS_PER_SUBJECT:
                    marks[subject] = value
                    break
                print(f"Marks must be between 0 and {MAX_MARKS_PER_SUBJECT}.")
            except ValueError:
                print("Please enter a valid number.")
    return marks


def total_marks(marks):
    """Add all marks together using +."""
    total = 0
    for value in marks.values():
        total = total + value
    return total


def average_marks(total, count):
    """Divide the total by the number of subjects using /."""
    return total / count


def percentage(obtained, maximum):
    """Percentage = (obtained / maximum) * 100."""
    return obtained / maximum * 100


def marks_lost(maximum, obtained):
    """Subtract obtained marks from maximum marks using -."""
    return maximum - obtained


def get_grade(pct):
    if pct >= 90:
        return "A+"
    elif pct >= 80:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 60:
        return "C"
    elif pct >= 50:
        return "D"
    return "F"


def main():
    print("=== Student Mark Calculator ===")
    name = input("Enter student name: ").strip() or "Student"

    subject_count = 0
    while subject_count < 1:
        try:
            subject_count = int(input("How many subjects? "))
            if subject_count < 1:
                print("Enter at least 1 subject.")
        except ValueError:
            print("Please enter a whole number.")

    subjects = [f"Subject {i}" for i in range(1, subject_count + 1)]
    marks = get_marks(subjects)

    max_total = subject_count * MAX_MARKS_PER_SUBJECT   # multiplication with *
    total = total_marks(marks)
    avg = average_marks(total, subject_count)
    pct = percentage(total, max_total)
    lost = marks_lost(max_total, total)

    print("\n=== Result ===")
    print(f"Student        : {name}")
    for subject, value in marks.items():
        print(f"{subject:<12}: {value}")
    print(f"Total marks    : {total} / {max_total}")
    print(f"Average        : {avg:.2f}")
    print(f"Percentage     : {pct:.2f}%")
    print(f"Marks lost     : {lost}")
    print(f"Grade          : {get_grade(pct)}")


if __name__ == "__main__":
    main()
