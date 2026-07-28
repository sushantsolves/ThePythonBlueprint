# ==========================================================
# PYTHON BLUEPRINT
# Chapter 04 : Conditional Statements
# ==========================================================


# ==========================================================
# 1. Conditional Statements
# ==========================================================

"""
Conditional Statements
"""

# Weather Logic

is_hot = False
is_cold = True

if is_hot:
    print("It's a hot day")

elif is_cold:
    print("It's a cold day")

else:
    print("It's a lovely day")



# ==========================================================
# 2. Practical Exercise
# ==========================================================

# Down Payment Exercise

price = 1000000
has_good_credit = True

if has_good_credit:
    down_payment = 0.1 * price
else:
    down_payment = 0.2 * price

print(f"Down payment: ${down_payment}")



# ==========================================================
# 3. Logical Operators
# ==========================================================

#! Logical Operators:
# and
# or
# not



# ==========================================================
# 4. Comparison Operators
# ==========================================================

#! Comparison Operators:
# >
# <
# ==
# !=
# >=
# <=



# ==========================================================
# JERRY'S NOTES (Additional Revision Points)
# ==========================================================

"""
Conditional statements allow a program to make decisions
based on whether a condition evaluates to True or False.
"""


#! Syntax

"""
if condition:
    statement

elif condition:
    statement

else:
    statement
"""


#! Truthy and Falsy Values

"""
Falsy Values

False
None
0
0.0
''
[]
{}
set()

Everything else is considered Truthy.
"""


#! Nested if

"""
if age >= 18:

    if has_license:
        print("Eligible to drive")

    else:
        print("License required")
"""


#! Short-Hand (Ternary Operator)

"""
status = "Adult" if age >= 18 else "Minor"
"""


#! Quick Revision

"""
Decision Making

if

↓

elif

↓

else
"""