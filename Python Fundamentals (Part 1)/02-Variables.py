name = "Harsh"  
Name = "Alex"  #Python is case-sensitive language i.e name and Name are different variables
age = 30  
PI = 3.14  
word = "arificial intelligence" 
is_student = True

print("My name is: " + name)  # print("My name is: ", name)
print(age, PI, word)

# Python is a dynamically typed language. It means we can change the type of a variable during program execution.
x = 10
print(type(x))
x = "Hello"
print(type(x))

# Multiple variable assignment
studentName, studentAge, city = "Harsh", 21, "Pune"
print(studentName, studentAge, city)

# Assigning same value to multiple variables: 
a = b = c = 100
print(a, b, c)

# Type casting :
x = "100"  # x is a string
y = int(x)  # y is type casted from string("100") to int(100) 
print(y)
print(type(y))

# Keywords are reserved words in Python & their meanings are predefined by the language. Examples- if,for,class,while,in,def, etc
# if = 10 ERROR

# NOTES: 
# 1. the names of variables (name, age, Pi, word, is_student), functions, methods,etc are called as Identifiers
# 2. Rules for Naming Variables: 
    # 1. Variable names can contain letters, numbers and underscores.
    # 2. Variable names cannot start with a number.
    # 3. Spaces are not allowed.
    # 4. Python keywords cannot be used as variable names.
    # 5. Variable names are case-sensitive.
    # 6. Special characters like @, $, % are not allowed.
