#list in python


students = ["Alice", "Bob", "Charlie"]

print(students)


#running a for loop

for i in range(len(students)):
    print(students[i])





#dictionary in python are like hashmaps in other languages
        # Example: [("name", "Alice"), ("age", "30")] → {"name": "Alice", "age": "30"}



def dictionary_example():
    student = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }

    print(student["name"])  # Acceso por clave
    print(student["age"])
    print(student["city"])

dictionary_example()



def forloop_example():
    students = {
        "Alice": 30,
        "Bob": 25,
        "Charlie": 35
    }

    for student in students:
        print(f"{student} is {students[student]} years old.")


forloop_example()




#list of dictionaries


students = [
    {"name": "Alice", "age": 30, "city": "New York"},
    {"name": "Bob", "age": 25, "city": "Los Angeles"},
    {"name": "Charlie", "age": 35, "city": "Chicago"}
]


for student in students:
    print(f"{student['name']} is {student['age']} years old and lives in {student['city']}.")