#printing patterns



# This code prints a right-angled triangle pattern using asterisks
# Example output:
for i in range(3):
  print("*" * (i + 1))



print("\n")


# This code prints a square pattern using asterisks
for i in range (3):
  print("* " * 4)


print("\n")

#this code prints an inverted right-angled triangle pattern using asterisks


for i in range (0,3):

    print("*" * (3 - i))



for i in range (4):
   for j in range (3,4):
      print("*")





#Exceptions in python


#try and except


try:
   value = int(input("Enter a number: "))
   
except ValueError:
   print("That's not a valid number. Please enter an integer.")

else: print("You entered:", value)









   #using def and parameters for dynamic input


def get_integer(prompt):
     while True:
         try:
             value = int(input(prompt))
         except ValueError:
             print("That's not a valid number. Please enter an integer.")
         else:
             return value
         

number = get_integer("Enter a number: ")
print("You entered:", number)







#with a while loop

while (1):
  try:
     value = int(input("Enter a number: "))

  except ValueError:
     print("That's not a valid number. Please enter an integer.")
     continue
  
  else:
      print("You entered:", value)
      break
  








