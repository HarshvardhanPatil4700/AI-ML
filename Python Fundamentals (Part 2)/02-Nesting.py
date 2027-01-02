# Nesting means placing one block of code inside another. In the context of conditional statements, it means putting one if (or if-elif-else) inside another. This helps when you need to make a decision based on another decision                         

username = input("enter username: ")
password = input("enter password: ")
if (username == "admin" and password == "pass") :
    print("Login successfull")
else :
    if (username != "admin") :
        print("Wrong username")
    else:
        print("Wrong password")

# Example : Result with grade
marks = int(input("Enter marks: "))
if marks >= 35 :
    print("Result: Pass")

    if marks >= 75 :
        print("Grade: Distinction")
    elif marks >= 60 :
        print("Grade: First class") 
    else :
        print("Grade: Second class")
else :
    print("Result: Fail")