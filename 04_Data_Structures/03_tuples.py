# ==========================================================
# PYTHON BLUEPRINT
# Chapter 08 : Tuples
# ==========================================================


# ==========================================================
# 1. Tuples
# ==========================================================

"""
Tuples
"""

#! Tuples are ordered, immutable collections that can store multiple items of different data types.



# ==========================================================
# 2. Creating Tuples
# ==========================================================

numbers = (10, 20, 30, 40, 50)

print(numbers)


# Single element tuple

single = (10,)

print(type(single))

# Without the comma, Python treats it as an integer.

not_a_tuple = (10)

print(type(not_a_tuple))



# ==========================================================
# 3. Accessing Tuple Elements
# ==========================================================

print(numbers[0])

print(numbers[-1])

print(numbers[1:4])



# ==========================================================
# 4. Tuple Packing and Unpacking
# ==========================================================

person = ("Sushant", 19, "CSE")

name, age, branch = person

print(name)

print(age)

print(branch)



# ==========================================================
# 5. Tuple Methods
# ==========================================================

numbers = (1, 2, 3, 2, 5, 2)

print(numbers.count(2))

print(numbers.index(3))



# ==========================================================
# Additional Notes
# ==========================================================

#! Properties of Tuples

"""
✓ Ordered

✓ Immutable

✓ Allow Duplicates

✓ Can Store Mixed Data Types
"""


#! Common Tuple Methods

"""
count()

index()
"""


#! Why use Tuples?

"""
Tuples are immutable.

Once created, their elements cannot be changed.

They are generally faster than lists and are useful
when data should remain constant.
"""


#! Tuple vs List

"""
List

[]

Mutable


Tuple

()

Immutable
"""


#! Packing

"""
student = ("Sushant", 19, "CSE")
"""

#! Unpacking

"""
name, age, branch = student
"""


#! Quick Revision

"""
Tuple

↓

Ordered

↓

Immutable

↓

Duplicates Allowed

↓

Indexing Supported

↓

Slicing Supported
"""