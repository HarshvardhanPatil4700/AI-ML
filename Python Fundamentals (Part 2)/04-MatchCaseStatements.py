# In Python, the match-case statements are an alternative to long chain of if-elif-else statements. They were introduced in Python 3.10 & we generally don’t see them much in production code. It has:
# 1. match - what you’re comparing 
# 2. case - the value or pattern to match against 
# 3. _ - wildcard (matches anything, like “default”) 

day = 2
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid day")


color = input("Enter color: ")
match color :
    case "red" :
        print("Stop")
    case "green" :
        print("Go")
    case "yellow" :
        print("Ready")
    case _ :
        print("Wrong color")