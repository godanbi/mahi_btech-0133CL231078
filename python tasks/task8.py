import json

students = [
    {"name": "Rahul", "age": 20, "city": "Bhopal", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Indore", "marks": 70},
    {"name": "Sneha", "age": 19, "city": "Delhi", "marks": 90}
]

try:
    
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    
    with open("students.json", "r") as file:
        data = json.load(file)

    print("Students with marks > 75:")
    for student in data:
        if student["marks"] > 75:
            print(student)

except FileNotFoundError:
    print("File not found!")

finally:
    print("JSON file operation completed.")