"""Functions for calculating and displaying student performance."""


def calculate_performance(name, marks):
    """
    Calculate a student's total, average, grade, and result.

    Marks should be a list of numbers from 0 to 100.
    """
    if not name or not name.strip():
        raise ValueError("Student name cannot be empty.")

    if not marks:
        raise ValueError("Enter marks for at least one subject.")

    # Convert marks to numbers and validate the allowed range.
    try:
        scores = [float(mark) for mark in marks]
    except (TypeError, ValueError):
        raise ValueError("All marks must be numbers.")

    if any(mark < 0 or mark > 100 for mark in scores):
        raise ValueError("Each mark must be between 0 and 100.")

    total = sum(scores)
    average = total / len(scores)

    # Assign a simple grade based on the average percentage.
    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    # A student passes this demo if every subject mark is at least 35.
    result = "Pass" if all(mark >= 35 for mark in scores) else "Needs Improvement"

    return {
        "name": name.strip(),
        "total": round(total, 2),
        "average": round(average, 2),
        "grade": grade,
        "result": result,
        "subjects_count": len(scores),
    }


def display_report(performance):
    """Print a formatted performance report."""
    print("\n" + "=" * 42)
    print("          STUDENT PERFORMANCE REPORT")
    print("=" * 42)
    print(f"Student name : {performance['name']}")
    print(f"Subjects     : {performance['subjects_count']}")
    print(f"Total marks  : {performance['total']:.2f}")
    print(f"Average      : {performance['average']:.2f}%")
    print(f"Grade        : {performance['grade']}")
    print(f"Result       : {performance['result']}")
    print("=" * 42)
