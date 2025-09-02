#File I/O

names = []


for _ in range(3):
  name = input("Enter a name: ")
  names.append(name)


#we can sort it

# for name in sorted(names):
#   print(f"The name is, {name}")



#open a file for writing

# file = open("names.txt", "w")
# file.write(names)
# file.close()

#this wont work because youre not appending

file = open("names.txt", "a")
for i, name in enumerate(sorted(names)):
    file.write(f"{i+1}. {name}\n")
file.close()




# file = open("names.txt","r")
# for line in file:
#    content = line.strip()  # Remove espacios en blanco y saltos de línea
#    print(f"Line content: {content}")




#demo of storaging data in a list from a file
name_list = []


with open("names.txt","r") as file:
      for line in file:
       name_list.append(line.rstrip())


for line in name_list:
    print(f"Name from list: {line}")


     
#we can also sort it in reverse order

for name in sorted(name_list, reverse=True):
    print(f"Reversed sorted name: {name}")