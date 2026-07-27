# ==========================================================
# PYTHON BLUEPRINT
# Chapter 03 : Operators and Math Module
# ==========================================================


# ==========================================================
# Arithmetic Operators
# ==========================================================

"""
Arithmetic Operators
"""

# +, -, *, /, //, %, **

print(10 // 3)   # Floor division (returns integer 3)
print(10 / 3)    # Division (returns float 3.33...)
print(10 % 3)    # Modulo (returns remainder 1)
print(10 ** 3)   # Exponentiation (10 to the power of 3)



# ==========================================================
# Augmented Assignment Operators
# ==========================================================

"""
Augmented Assignment Operators
"""

# += , -= , *= , /= , //= , %= , **=

x = 10
x += 3          # Equivalent to x = x + 3



# ==========================================================
#! Operator Precedence
# ==========================================================

"""
Operator Precedence (Order of Operations)
"""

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



# ==========================================================
#! Math Module
# ==========================================================

"""
Math Module
"""

import math

print(round(2.9))      # 3
print(abs(-2.9))       # 2.9 --> returns positive

print(math.ceil(2.2))   # 3 (Rounds up) --> always return integer next to it
print(math.floor(2.9))  # 2 (Rounds down) --> always return integer lower than it




# ==========================================================
# JERRY'S NOTES (Additional Revision Points)
# ==========================================================

#! Arithmetic Operators

"""
+   Addition

-   Subtraction

*   Multiplication

/   Division (Returns float)

//  Floor Division

%   Modulus (Remainder)

**  Exponentiation
"""


#! Comparison Operators

"""
==

!=

>

<

>=

<=

Always returns True or False.
"""


#! Assignment Operators

"""
=

+=

-=

*=

/=

//=

%=

**=
"""


#! Logical Operators

"""
and

or

not
"""


#! Common Built-in Functions

"""
round(x)

abs(x)

pow(a, b)

max()

min()

sum()
"""


#! Common Math Module Functions

"""
math.ceil()         -> round to next integer value

math.floor()        -> round to the last integer

math.sqrt()         -> return sqrt of the value    

math.factorial()    -> return factorial of the value

math.pi             -> to get the value of pi in function

math.e              -> to get the exponential value in a function

math.sin()          -> return the value of sin for specific value

math.cos()          -> return the value of cos for specific value

math.tan()          -> return the value of tan for specific value

math.log()          -> return the value of log for specific value
"""


#! Difference between / and //

"""
/

Always returns a float.

Example:

10 / 3

Output:

3.333333...


//

Returns the floor value.

Example:

10 // 3         -> math.floor(10/3)

Output:

3
"""


#! Quick Revision

"""
Operator Precedence

()

**

+x  -x

*  /  //  %

+  -

Comparison

not

and

or
"""