# The input() function is used to take input from user through the keyboard while the program is running. Whatever the user types in input prompt is returned as a string.

A = input("Enter value of A:")
print(A, type(A)) # the user input is string data type by default

username = input("Enter your name:")
print("Welcome", username)

# Taking Multiple inputs:
a, b = input("Enter two numbers: ").split() #split() separates the input into multiple parts using whitespace by default. a, b :- assigns the first value to a and the second value to b.Both a and b are stored as strings 
print(a)
print(b)

# Taking Multiple Integer Inputs Using map()
c, d = map(int, input("Enter two numbers: ").split()) 
#split() separates the input into multiple parts using whitespace by default. map(int, ...) converts each separated value into an integer. c, d assigns the converted values to the respective variables. print(c + d) adds both integers and displays the result.
print(c + d)

# Average of 2 numbers : 
# Approach 1:
# num1 = float(input("Enter 1st num: "))
# num2 = float(input("Enter 2nd num: "))
# avg = (num1 + num2) / 2
# print("Average of 2 numbers:", avg)

# Approach 2:
num1,num2 = map(float, input("Enter two numbers to calculate Average: ").split())
print((num1 + num2) / 2)

# Calculate average of N numbers
nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
avg = sum(nums) / len(nums)
print("Average =", avg)

# Important Points
# 1. input() always returns a string (str).
# 2. Use int() to convert input into an integer.
# 3. Use float() to convert input into a float.
# 4. Use split() to separate multiple inputs.
# 5. Use map() to apply type conversion to multiple input