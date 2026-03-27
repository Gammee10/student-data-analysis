# Student Data Analysis Project

# Dataset (list of students)
students = [
    {"name": "Abel", "age": 20, "score": 85},
    {"name": "Sara", "age": 22, "score": 90},
    {"name": "John", "age": 19, "score": 75},
    {"name": "Marta", "age": 21, "score": 88},
    {"name": "David", "age": 23, "score": 95}
]

# Number of students
total_students = len(students)

# Calculate total age and score
total_age = 0
total_score = 0

for student in students:
    total_age += student["age"]
    total_score += student["score"]

# Calculate averages
average_age = total_age / total_students
average_score = total_score / total_students

# Find highest and lowest score
scores = [student["score"] for student in students]
highest_score = max(scores)
lowest_score = min(scores)

# Display results
print("Total students:", total_students)
print("Average age:", average_age)
print("Average score:", average_score)
print("Highest score:", highest_score)
print("Lowest score:", lowest_score)