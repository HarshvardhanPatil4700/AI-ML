# Loop control statements - Python gives us some tools to control how loops behave & a classical example of them are 2 statement: 
# 1. break - It stops and terminates the loop immediately. 
# Break at multiple of 6 :
i = 0
while (i <= 10) : 
    i += 1
    if (i % 6 == 0) :
        break
    print(i,end=", ")

# 2. continue - It skips the rest of the current iteration and moves to the next one. 
# Skip the multiples of 3 :
print()
I = 1
while (I <= 10) :
    if(I % 3 == 0) :
        I += 1
        continue
    print(I,end=" ")
    I += 1  

# Print all odd nos :
print("\nOdd numbers:",end=" ")
# i = 0
# while(i <= 10) :
#     print(i+1)
#     i += 2
    
j = 0
while (j <= 10) :
    if(j % 2 == 0) :
        j += 1
        continue
    print(j, end=", ")
    j += 1