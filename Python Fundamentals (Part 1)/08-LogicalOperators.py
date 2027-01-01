# Logical Operators - used to combine boolean values. 
# Operators:- 1. and - Returns True if both conditions are True.
            # 2. or - Returns True if at least one condition is True.
            # 3. not - Reverses the Boolean result.

x = 10  
y = 20  
z = 5  

# AND  
print(x > z and y > x) # True and True = True
print((5 > 3) and (3 > 8)) # True and False = False

# OR  
print(x > y or y > z) # False or True = True 
print((5 > 8) or (3 < 1)) # False or False = False

# NOT  
print(not (x > y)) # not(False) = True 
print(not(5 > 8))
print(not(5 != 8))