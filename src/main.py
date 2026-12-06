"""Interactive command-line Student Performance Tracker."""

from tracker import calculate_performance, display_report


def main():
    print("=" * 42)
    print("          STUDENT PERFORMANCE TRACKER")
    print("=" * 42)

    # Ask the user to enter student information at runtime.
    name = input("\nEnter student name: ").strip()

    try:
        subject_count = int(input("Enter number of subjects: "))
        if subject_count < 1:
            print("Please enter at least one subject.")
            return

        marks = []
        for number in range(1, subject_count + 1):
            mark = float(input(f"Enter marks for subject {number} (0-100): "))
            marks.append(mark)

        # Calculate and display the student's performance.
        report = calculate_performance(name, marks)
        display_report(report)

    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
