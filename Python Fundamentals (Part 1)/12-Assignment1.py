# Q1. Write a program that asks the user for their name, age and marks, then prints a sentence
name = input("Enter name: ")
age = int(input("Enter age: "))
marks = float(input("Enter marks: "))
print("Hello", name + ", you are", age, "years old.")
result = "Congrats! PASS" if marks > 35 else "FAIL"
print(result)

# Q2. Take two numbers as input from the user and print their sum,diff,product,quotient
# n1 = int(input("Enter 1st number:")) n2 = int(input("Enter 2nd number:"))
n1,n2 = map(int, input("Enter two numbers: ").split())
print(f"{n1} + {n2} = {n1 + n2}")
print(f"{n1} - {n2} = {n1 - n2}")
print(f"{n1} * {n2} = {n1 * n2}")
print(f"{n1} / {n2} = {n1 / n2}")

# Q3. Ask the user to enter two integers and one float. Convert them all to floats and print their average.
# a,b,c = map(float, input("Enter two numbers: ").split())
# print("Average = " + (a+b+c)/3)
print("Enter numbers to calculate their numbers: ")
nums = list(map(float, input("Enter numbers to calculate Average: ").split()))
avg = sum(nums) / len(nums)
print("Average = ", avg)

# Q4. The user enters a string containing a number (e.g. "45"). Convert it to: an integer,float,string again.Print all three values with their types.
userInput = input("Enter a number: ")
u1 = int(userInput)
u2 = float(userInput)
u3 = str(userInput)
# print(u1, type(u1))
# print(u2, type(u2))
# print(u3, type(u3))
for x in (int(userInput), float(userInput), str(userInput)):
    print(x, type(x))

# Q5. Evaluate and print the result of the following expression: x = 10 + 3 * 2 ** 2
x = 10 + 3 * 2 ** 2
print(f"x = {x}") # acc to operator precedence priority:- ** -> * -> + .Evaluation: x = 10+3*(2 pow(2)) -> 10+3*4 -> 10+12 = 22

# Q6. Write a program to swap values of two numbers entered by the user.
X,Y = map(int, input("Enter two numbers: ").split())
print("Before Swap: ",X,Y)
# X, Y = Y, X 
temp = X
X = Y
Y = temp
print("After Swap: ",X,Y)

# Q7. Ask the user for a temperature in Celsius (string input). Convert it to float, then calculate and print temperature in Fahrenheit. Conversion formula: FahrenheitTemp = (CelsiusTemp∗(9/5))+ 32
celsius_temp = float(input("Enter a temperature in Celsius: "))
fahrenheit_temp = (celsius_temp * (9/5)) + 32
print("CelsiusTemp:", celsius_temp, "FahrenheitTemp:", round(fahrenheit_temp, 2))

# Q8. Take the radius (r) as user input and print the area. Use the formula: Area = π*r**2  (value of π = 3.14)
r = float(input("Enter radius: "))
print("Area:", (3.14 * r**2))

# Q9. Ask the user to enter Principal (P), Rate (R), and Time (T), convert all three to floats, and calculate and print Simple Interest using the formula: SI = (P × R × T) / 100.
P,R,T = map(float, input("Enter P, R, T: ").split())
SI = (P*R*T) / 100
print(f"P = {P} \nR = {R} \nT = {T} \nSI = {SI}") 

# Q10. Take a decimal number as input (like "45.78") and output its: integer part-45, fractional part- .78
num = float(input("Enter a decimal number: "))
print("Integer part:", int(num))
# integer = int(num)
# fractional = round((num - integer) * 1000)
print("Fractional part:", round(num - int(num), 3))

# Using while loop: (Use this: If user input is not converted from String to float as num = float(input("Enter a decimal number: ")))  bcoz it uses String indexing or slicing as the user input is String by deafult
number = input("Enter a decimal number: ")
i = 0
while i < len(number) and number[i] != ".":
    i += 1

print("Integer part:", number[:i])
print("Fractional part:", number[i+1:])