# Conditional Statements:let our program decide what to do based on conditions (i.e. true or false expressions). 
# There are 3 main conditional statements in Python:  
# 1. if - used to test a condition. If it’s True, the indented block runs.
num = 18
if (num % 2 == 0) :
    print("Even number")

# 2. else - else block runs if all above conditions are false. 
age = int(input("Enter age : "))
if (age >= 18) :
    print("Eligible to Vote")
else :
    print("Not eligible to Vote")

# 3. elif - (“else if”) used when we have multiple conditions to check.
color = input("Enter color: ")
if (color == "red") :
    print("Stop")
elif (color == "green") :
    print("Go")
elif (color == "yellow") :
    print("Ready")
else :
    print("Wrong color entered")

# Note: we can write the 'if' condition individually as: if(...) : 
# But we cannot write the 'elif' and 'else' individually. These are written along with 'if' condition only

# Examples:
# 1. classify users based on their age:
Age = int(input("Enter your age : "))
if (Age < 13) :
    print("Child")
elif (Age >= 13 and Age < 18) :
    print("Teenager")
else:  
    print("Adult") 

# 2. Login system: 
username = input("enter username: ")
password = input("enter password: ")
if (username == "admin" and password == "pass") :
    print("Login successfull")
elif (username != "admin"): 
    print("Wrong username")
else :
    print("Wrong password")

# 3. Odd or Even number: 
x = int(input("Enter a number to check if it is odd or even: "))
if x % 2 == 0 :
    print("Even number")
else: 
    print("Odd number")

# 4. To check multiple of any number:
n = int(input("Enter a number: "))
if n % 7 == 0 :
    print(f"{n} is multiple of 7")
else :
    print(f"{n} is not a multiple of 7")
