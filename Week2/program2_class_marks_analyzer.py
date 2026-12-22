# Program 2: Class Marks Analyzer (10 Students)
# Stores names and marks in lists, then prints topper, lowest scorer,
# class average, and how many students scored above average.

names = [
    "Aarav", "Diya", "Rohan", "Ananya", "Kabir",
    "Meera", "Vivaan", "Sneha", "Arjun", "Priya",
]
marks = [92, 88, 74, 96, 61, 83, 48, 79, 85, 62]

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

# Collect all students matching highest/lowest (handles ties too)
toppers = [names[i] for i in range(len(marks)) if marks[i] == highest]
lowest_scorers = [names[i] for i in range(len(marks)) if marks[i] == lowest]

# Count students who scored strictly above the class average
above_avg_students = [
    names[i] for i in range(len(marks)) if marks[i] > average
]

print("Student Marks List")
print("-" * 24)
for i in range(len(names)):
    print(f"{i + 1:2d}. {names[i]:<10} : {marks[i]}")

print("\nClass Summary")
print("-" * 24)
print(f"Topper        : {', '.join(toppers)} ({highest})")
print(f"Lowest Scorer : {', '.join(lowest_scorers)} ({lowest})")
print(f"Class Average : {average:.2f}")
print(f"Above Average : {len(above_avg_students)} students")
print(f"Names (>Avg)  : {', '.join(above_avg_students)}")
