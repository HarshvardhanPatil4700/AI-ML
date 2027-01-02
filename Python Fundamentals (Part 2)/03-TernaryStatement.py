# Ternary statements (or conditional expressions) are just another compact way to writing our if-else statements in one-line. One line decided between 2 values based on condition. 
# Ternary statement Syntax: value_if_true if condition else value_if_false 

n = 10
res = "Even" if n % 2 == 0 else "Odd"
print(res)

mark = int(input("Enter marks: "))
result = "Pass" if (mark >= 35) else "Fail"
print(result)

a = 25
b = 15
greatest = a if a > b else b
print("Greatest:", greatest)

# Nested Ternary Operator - You can also use a ternary operator inside another ternary operator.
marks = 85
Result = "Distinction" if marks >= 75 else "First Class" if marks >= 60 else "Pass" if marks >= 35 else "Fail"
print(Result)