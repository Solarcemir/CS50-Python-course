#libraries in python


import math
import random


def random_choice(choices):
    return random.choice(choices)

an_array = [1,4,2,5,2,"cacaloca","hello",3.5]


for i in range(0, len(an_array)):
    print(random_choice(an_array))




#printing squares of numbers from 1 to 10
for i in range(1, 11):
    print(f"The square of {i} is {math.pow(i, 2)}")




#import from


from numpy import mean, median, std, var
data = [1, 2, 3, 4, 5]
print(f"The mean of the data is {mean(data)}")
print(f"The median of the data is {median(data)}")
print(f"The standard deviation of the data is {std(data)}")
print(f"The variance of the data is {var(data)}")


import matplotlib.pyplot as plt


# Sample data
X = [424,21,45,66,2,1]
Y= [1,2,3,4,5,6]

plt.plot(X, Y)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Sample Line Plot')
plt.show()



#this module is used to access command line arguments

import sys


if len(sys.argv) < 1:
    print("No command line arguments provided.")

else:
    print("Command line arguments:")
    for arg in sys.argv[1:]:
        print(arg)



#slices

a = "Hello, World!"
print(a[0:5])  # Output: Hello
print(a[7:12]) # Output: World

slice_obj = slice(0, 5)
print(a[slice_obj])  # Output: Hello