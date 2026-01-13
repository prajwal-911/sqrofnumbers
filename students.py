students = [
    {"id": 1, "name": "Praj", "age": 20, "course": "Python"},
    {"id": 2, "name": "Vijay", "age": 21, "course": "CS"},
    {"id": 3, "name": "Praj", "age": 20, "course": "ENG"}
]

print("Student Details\n")

for s in students:
    print(f"ID: {s['id']}")
    print(f"Name: {s['name']}")
    print(f"Age: {s['age']}")
    print(f"Course: {s['course']}")
    print("-" * 20)
