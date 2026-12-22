"""Week 2 - Program 2: Class Marks Analyzer.

Stores the names and marks of 10 students in parallel lists, then reports
the topper, lowest scorer, class average, and count of students scoring
above average.
"""


def analyze_class_marks(names: list[str], marks: list[float]) -> None:
    """Display summary statistics for students and their marks."""
    if len(names) != len(marks) or not marks:
        raise ValueError("Names and marks must be non-empty and equal length.")

    total_students = len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)
    average_mark = sum(marks) / total_students

    # List comprehensions handle ties cleanly if multiple students share a score
    toppers = [
        name for name, score in zip(names, marks) if score == highest_mark
    ]
    lowest_scorers = [
        name for name, score in zip(names, marks) if score == lowest_mark
    ]
    above_average_students = [
        (name, score)
        for name, score in zip(names, marks)
        if score > average_mark
    ]

    print(f"=== Class Marks Summary ({total_students} Students) ===")
    print(f"{'No.':<4} {'Student Name':<18} {'Marks':>6}")
    print("-" * 30)
    for index, (name, score) in enumerate(zip(names, marks), start=1):
        print(f"{index:<4} {name:<18} {score:>6.1f}")

    print("\n--- Performance Analysis ---")
    print(f"Topper        : {', '.join(toppers)} ({highest_mark:.1f}/100)")
    print(
        f"Lowest Scorer : {', '.join(lowest_scorers)} ({lowest_mark:.1f}/100)"
    )
    print(f"Class Average : {average_mark:.2f}/100")
    print(
        f"Above Average : {len(above_average_students)} "
        f"out of {total_students} students"
    )
    names_list = ", ".join(name for name, _ in above_average_students)
    print(f"Students >Avg : {names_list}")


def main() -> None:
    """Initialize 10 student records and analyze their marks."""
    student_names = [
        "Aarav Sharma",
        "Diya Patel",
        "Rohan Verma",
        "Ananya Iyer",
        "Kabir Singh",
        "Meera Nair",
        "Vivaan Gupta",
        "Sneha Joshi",
        "Arjun Reddy",
        "Priya Kulkarni",
    ]
    student_marks = [92, 88, 74, 96, 61, 83, 48, 79, 85, 62]

    analyze_class_marks(student_names, student_marks)


if __name__ == "__main__":
    main()
