# ==========================================================
# PYTHON BLUEPRINT
# Chapter 01 : Variables, Datatypes, User Input & Type Conversion
# ==========================================================


# ==========================================================
# A simple statement calling a built-in function
# ==========================================================

print("Sushant Raj")


# Evaluating a string expression (String multiplication)
# This evaluates to a value of 10 asterisks before printing
print('*' * 10)



# ==========================================================
# Variables and Datatypes
# ==========================================================

"""
Variables and Datatypes
"""

#! Python is a dynamically typed language, so there is no neeed to pre defined the datatype of a variable.

price = 10              # Integer
rating = 4.9            # Float
name = 'Sushant'        # String
is_published = True     # Boolean


# The "Hospital Patient" exercise solution
full_name = 'John Smith'
age = 20
is_new = True



# ==========================================================
# User Input and Type Conversion
# ==========================================================

"""
User Input and Type conversion
"""

# Receiving input and string concatenation
name = input('What is your name? ')
favourite_colour = input('What is your favourite colour? ')
print(name + ' likes ' + favourite_colour)


# Ex- Age Calculator (Technical Note: 2026 is used as a hardcoded demo value)
birth_year = input('Birth year: ')
age = 2026 - int(birth_year)
print(age)


# Ex- Weight Converter (Pounds to Kilograms)
weight_lbs = input('Weight (lbs): ')
weight_kg = int(weight_lbs) * 0.45
print(weight_kg)



# ==========================================================
# JERRY'S NOTES (Additional Revision Points)
# ==========================================================

"""
Python Built-in Datatypes

int     -> Integer
float   -> Decimal Number
str     -> Text
bool    -> True / False
complex -> Complex Numbers

Examples:
10
3.14
"Python"
True
4 + 5j
"""


#! Type Conversion Functions

"""
int()
float()
str()
bool()

Examples:

age = int("20")
price = float("19.99")
number = str(100)
status = bool(1)
"""


#! Useful Built-in Function

"""
type(variable)

Example:

name = "Sushant"
print(type(name))

Output:
<class 'str'>
"""


#! Important Note

"""
input()

Always returns data as a STRING.

Therefore,

age = input("Age: ")

will NOT store an integer.

To perform calculations, convert it first.

Example:

age = int(input("Age: "))
"""