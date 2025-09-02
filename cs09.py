import csv

# Solo agrega encabezado si el archivo no existe
import os
file_exists = os.path.exists("students.csv")

with open("students.csv", "a", newline="") as file:
    if not file_exists:
        file.write("Name,Age,City\n")  # sin espacios extra

    name = input("Enter name: ")
    age = input("Enter age: ")
    city = input("Enter city: ")
    file.write(f"{name},{age},{city}\n")  # sin espacios extra

# Leer CSV
student_info = []

with open("students.csv", "r") as file:
    for line in file:
        student_info.append(line.rstrip().split(","))

# Ignoramos la primera fila (encabezado)
for student in student_info[1:]:
    print(f"Student name: {student[0]}, age: {student[1]}, city: {student[2]}")
