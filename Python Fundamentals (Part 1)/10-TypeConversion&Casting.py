# 1. Type conversion (Implicit Conversion) is the process in which Python automatically (implicitly) converts one data type into another data type. Usually occurs when Python can safely convert a data type without losing information between the compatible data types
A = 5  
B = 3.0  
print(A + B, type(A + B)) # Python converts ans from int into float by default 
# int to complex
x = 10
y = 2 + 3j
z = x + y
print(z)        # (12+3j)
print(type(z))  # complex
# float to complex
p = 5.5
q = 2 + 3j
r = p + q
print(r)        # (7.5+3j)
print(type(r))  # complex

# 2. Type casting (Explicit Conversion) is the process of manually converting one data type into another data type using built-in functions. Possible when the target type's conversion function accepts the given value. The int(),float(),str(),bool(),list(),tuple() are common type conversion functions. 
X = 10  # int  
Y = float(X)  # convert to float  
Z = str(X)    # convert to string 
print(X,Y,Z)
val = int("123")
print(val, type(val))

# float to int
b = 10.5
print(int(b))         # 10 (Decimal part removed)

# int to string
c = 100
print(str(c))         # "100"

# string to int
d = "200"
print(int(d))         # 200

# string to float
e = "10.5"
print(float(e))       # 10.5

# int to boolean -> False = 0, True = all the non-zero values
f = 1
f1 = 0 
print(bool(f))        # True
print(bool(f1))       # False

# list to tuple
g = [10, 20, 30]
print(tuple(g))       # (10, 20, 30)

# tuple to list
h = (10, 20, 30)
print(list(h))        # [10, 20, 30]

# list to set (removes duplicates)
i = [10, 20, 20, 30]
print(set(i))         # {10, 20, 30}

'''
1. Possible Type Conversion (Implicit): int → float, int → complex, float → complex
2. Possible Type Casting (Explicit): int → float, int → complex, int → str, int → bool, float → int, float → complex, float → str, float → bool, str → int, str → float, str → bool, complex → str, complex → bool, list → tuple, list → set, tuple → list, tuple → set, set → list, set → tuple, list → str, tuple → str, set → str.
'''