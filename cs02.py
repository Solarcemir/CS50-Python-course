#example reading csv files with Split Method
# This code reads a CSV-like string and splits it into records

csv_data = ["name,age,city",
            "Alice,30,New York",
            "Bob,25,Los Angeles",
            "Charlie,35,Chicago"]

def parse_csv(data):
    headers = data[0].split(",")  # Opcional: no lo usas, pero puedes guardarlo
    parsed_data = []

    for line in data[1:]:
        values = line.split(",")
        
        name = values[0]
        age = int(values[1])
        city = values[2]

        parsed_data.append({
            "name": name,
            "age": age,
            "city": city
        })
    
    return parsed_data 

parsed_records = parse_csv(csv_data)
for record in parsed_records:
    print(record)




#another way with zip and dict

csv_data = ["name,age,city",
            "Alan,30,New York",
            "Cody,5,Las vegas",
            "Craig,77,Munich"]

def parse_csv(data):
    headers = data[0].split(",")
    parsed_data = []

    for line in data[1:]:
        values = line.split(",")
        record = dict(zip(headers, values))
        parsed_data.append(record)

    return parsed_data  # ✅ Fuera del for

parsed_records = parse_csv(csv_data)
for record in parsed_records:
    print(record)

    
        # zip(headers, values) pairs each header with its corresponding value:
        # Example: ["name", "age"] + ["Alice", "30"] → [("name", "Alice"), ("age", "30")]

        # dict(...) converts these pairs into a dictionary:
        # [("name", "Alice"), ("age", "30")] → {"name": "Alice", "age": "30"}





#Math on python 

x = int(input("Enter a number X: "))
y = float(input("Enter a number Y: "))
z = x + y
print(f"The sum of {x} and {y} is: {z}")
print(f"The type of  Z is: {type(z)}")


#round

z = round(z)  # Round to the nearest integer

z = round(z, 2)  # Round to 2 decimal places
print(f"The rounded value of Z is: {z}")



#match in python

def match_example(value):
    match value:
        case 1:
            return "You entered one."
        case 2:
            return "You entered two."
        case 3:
            return "You entered three."
        case _:
            return "You entered something else."
        
# Example usage
print(match_example(1))  # Output: You entered one.




