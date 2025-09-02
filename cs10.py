students = []


try:
  with open("students2.csv", "a") as file:
    for _ in range(2):
      name = input("Enter your name").replace(",","")
      address = input("Enter your address").replace(",","")
      file.write(f"{name},{address}\n")

except Exception as e:
  print(f"Error writing the file {e}")
      


try:
  with open("students2.csv") as file:
    for line in file:
      line = line.rstrip()

      if "," not in line:
        print("someone added a , in here")
        continue

      name, city = line.split(",",1)
      student = {"name":name, "city": city}
      students.append(student)

except Exception as e:
  print(f"Error in the {e}")




# try:
#   with open("students2.csv","r") as file:
#     for line in file:
#       print(f"{line}".rstrip())

# except Exception as e:
#   print(f"Error opening the file: {e}")




#now that we know how to read and write in a file, we can sort it via key


def get_name(student):
  return student["name"]


for student in sorted(students, key = get_name):
  print(f"{student['name']} is in {student['city']}")


for student in sorted(students, key = lambda x: x["name"]):
  print("**************")
  print(f"{student['name']} is in {student['city']}")