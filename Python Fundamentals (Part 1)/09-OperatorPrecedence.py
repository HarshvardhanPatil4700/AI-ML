# Operator precedence: Operators have a priority; it means there is a specific order in which operations are performed when we have multiple operators appearing in the same expression.
# 1. () – Parentheses (Highest priority)
# 2. ** – Exponentiation
# 3. +x, -x, ~x – Unary operators
# 4. *, /, //, % – Multiplication, division, floor division, modulus
# 5. +, - – Addition, subtraction
# 6. <<, >> – Bitwise shifts
# 7. & – Bitwise AND
# 8. ^ – Bitwise XOR
# 9. | – Bitwise OR
# 10. <, <=, >, >=, !=, == – Comparison operators
# 11. not – Logical NOT
# 12. and – Logical AND
# 13. or – Logical OR
# 14. =, +=, -=, etc. – Assignment operators
# Note: when we have operators with same precedence then we perform the operaation from left to right.
# Eg: 10/2*5 -> Here, the / (division) and * (multiplication) have same precedence so it performed from left to right as: 10/2*5 = 5*5 = 25

# 1. Parentheses
print((5 + 3) * 2)       # 16

# 2. Exponentiation
print(2 ** 3)            # 8

# 3. Unary Operators
print(-5 + 10)           # 5

# 4. Multiplication, Division, Floor Division, Modulus
print(10 + 5 * 2)        # 20
print(10 / 2)            # 5.0
print(10 // 3)           # 3
print(10 % 3)            # 1

# 5. Addition and Subtraction
print(10 + 5 - 3)        # 12

# 6. Bitwise Shift Operators
print(5 << 1)            # 10
print(10 >> 1)           # 5

# 7. Bitwise AND
print(5 & 3)             # 1

# 8. Bitwise XOR
print(5 ^ 3)             # 6

# 9. Bitwise OR
print(5 | 3)             # 7

# 10. Comparison Operators
print(10 > 5)            # True

# 11. Logical NOT
print(not (10 > 5))      # False

# 12. Logical AND
print(10 > 5 and 5 > 2)  # True

# 13. Logical OR
print(10 < 5 or 5 > 2)   # True

# 14. Assignment Operators
x = 10
x += 5
print(x)                 # 15