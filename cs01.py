
#function to calculate factorial using recursion
def cacaloca (a,c):
    if a == 0:
        return c
    else:
        return cacaloca(a-1,c*a)
    

result = cacaloca(5,1)
print(result)



# strip
#strip leading and trailing whitespace from a string
str = "   Hello, World! or my name is John"
print(str)
str = str.strip()
print(str)



#two sums leetcode problem
def two_sums(nums, target):
    hash = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in hash:
            return hash[complement],i
        hash[num] = i

    return None
    
    
# Example usage
nums = [2, 7, 11, 15]
target = 9
result = two_sums(nums, target)

print(result)  # Output: (0, 1)



#inputs

name = input("Enter your name: ")
name = name.strip()  # Remove leading and trailing whitespace
name = name.title() # Capitalize the first letter of each word

print(f"Hello, {name} welcome to the program!")



#split method

first, second = name.split(" ", 1)  # Split the name into first and second parts
print(f"First Name: {first}")
print(f"Second Name: {second}")


#string methods
example = "Hello, World!"
print(example.lower())  # Convert to lowercase
print(example.upper())  # Convert to uppercase
print(example.replace("World", "Python"))  # Replace substring

print(example.split(","))  # Split string by comma
print(type(example.split(",")))  # Check the type of the result





