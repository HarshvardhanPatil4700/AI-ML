# A loop lets us execute a block of code multiple times: either a set number of times or until a condition is met. 
# Python has 2 main types of loops: 
# 1. while loop - repeat until while a condition is True
# 2. for loop - iterate over a sequence (like a list, string, or range)  

i = 1  #Iterator
while i <= 5 :
    print(i)
    i += 1;
print("value of i after while loop completion: ", i) # i = 6 after while loop as the 5th iteration adds 1 to it but as 6 > 5 that iteration is not executed

print("\n5 to 1 :", end = " ")
I = 5
while I >= 1 :
    print(I, end=" ")
    I -= 1;

# Multiplication table: 
n = int(input("\nEnter a number for multiplication table: "))
j = 1
while (j <= 10) :
    print(f"{n} x {j} = {n*j}")
    j += 1

# An infinite loop is a loop that keeps executing continuously because its condition never becomes False.We should try to never unintentionally create such a loop.
# while 3 > 1 : 
#     print("ggs")

# while True :
#     print("HelloWorld")


# 'in' is the membership operator
s = "HelloWorld"
if 'o' in s :  # the in keyword is used to check whether an element exists inside a sequence or collection.
    print("o is present in string")
# FOR LOOP: In Python, a for loop is used to iterate (loop) over a sequence, such as a list, tuple, string, or range, and execute a block of code for each item in that sequence. 

str = "hello"
for char in str :
    print(char,end=" ")    

print("\n0 to 4 :")
for i in range(5) :  
    print(i)
# the range() function is used to generate a sequence of numbers, mainly when working with for loops. Different ways to use range() in Python: 
# 1. range(stop) – Generates numbers starting from 0 up to (but excluding) the stop value.
# 2. range(start, stop) – Generates numbers from the specified start value up to (but excluding) the stop value.
# 3. range(start, stop, step) – Generates numbers from start to stop with a specified increment or decrement.
# 4. Negative step – Generates numbers in descending order by decreasing the value in each iteration.