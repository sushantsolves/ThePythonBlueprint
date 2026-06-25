# Arithmetic Operators
# +, -, *, /, //, %, | |
print(10 // 3)  # Floor division (returns integer 3)
print(10/3)     # Division (return float 3.33..)
print(10 % 3)   # Modulo (returns remainder 1)
print(10 ** 3)  # Exponentiation (10 to the power of 3)


# Augmented Assignment Operators
# += , -= , *= , /= , //= , %= , **=
x = 10
x += 3  # Equivalent to x = x + 3


# Operator Precedence (Order of Operations)
# 1. Parentheses ()
# 2. Exponentiation **
# 3. Unary plus/minus (+x , -x)
# 4. Multiplication/Division (* / // %)
# 5. Addition/Subtraction (+ -)
# 6. Comparison (==, !=, >, <, >=, <=)
# 7. Logical NOT (not)
# 8. Logical AND (and)
# 9. Logical OR (or)
# 10. If there is of one line then check from left to right in the program.




"""Math Module"""
import math
print(round(2.9))     # 3
print(abs(-2.9))      # 2.9 --> returns positive
print(math.ceil(2.2)) # 3 (Rounds up) --> always return integer next to it
print(math.floor(2.9))# 2 (Rounds down) --> always return integer lower than it