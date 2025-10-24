from functools import reduce

# Function to calculate average marks using *args
def calculate_average(*args):
    return sum(args) / len(args)


# Function to convert marks to grades using map() and lambda
def convert_to_grades(marks):
    return list(map(lambda m: "A" if m >= 90 else "B" if m >= 80 else "C" if m >= 70 else "F", marks))


# Filter function to find students who passed (grade not "F")
def filter_passed_students(students):
    return list(filter(lambda s: s["grade"] != "F", students))


# Use reduce() to find the highest score among all students
def highest_score(students):
    return reduce(lambda x, y: x if x["average"] > y["average"] else y, students)


# Recursive function to print first n students' details
def print_students_recursively(students, n):
    if n == 0:
        return
    student = students[n - 1]
    print(f"Name: {student['name']}, Age: {student['age']}, Average: {student['average']:.2f}, Grade: {student['grade']}")
    print_students_recursively(students, n - 1)


# Function using **kwargs to dynamically store student details
def create_student(**kwargs):
    return kwargs


# -------------------------
# Main Program
# -------------------------

# Creating student records dynamically
s1 = create_student(name="Alice", age=20)
s2 = create_student(name="Bob", age=21)
s3 = create_student(name="Charlie", age=22)
s4 = create_student(name="David", age=23)

# Assign marks and compute averages + grades
student_marks = {
    "Alice": [85, 90, 78],
    "Bob": [92, 88, 95],
    "Charlie": [60, 70, 65],
    "David": [45, 50, 55]
}

students = []

for s in [s1, s2, s3, s4]:
    marks = student_marks[s["name"]]
    avg = calculate_average(*marks)
    grade = convert_to_grades([avg])[0]
    s["average"] = avg
    s["grade"] = grade
    students.append(s)

# Display all students
print("All Students:")
for student in students:
    print(f"{student['name']} - Avg: {student['average']:.2f}, Grade: {student['grade']}")

# Filter passed students
passed_students = filter_passed_students(students)
print("\nPassed Students:")
for student in passed_students:
    print(student["name"])

# Find highest scorer
top_student = highest_score(students)
print(f"\nTop Student: {top_student['name']} with Avg: {top_student['average']:.2f}")

# Print first n students recursively
print("\nFirst 3 Students (Recursively Printed):")
print_students_recursively(students, 3)
