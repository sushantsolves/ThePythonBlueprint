# ==========================================================
# PYTHON BLUEPRINT
# Chapter 06 : Lists
# ==========================================================


# ==========================================================
# 1. Lists
# ==========================================================

"""
Lists
"""

#! Lists are ordered, mutable collections that can store multiple items of different data types.



# ==========================================================
# 2. Example : Find Largest Number
# ==========================================================

# Find Largest Number

numbers = [3, 6, 2, 8, 4, 10]

max_val = numbers[0]

for num in numbers:
    if num > max_val:
        max_val = num

print(max_val)



# ==========================================================
# 3. Exercise : Remove Duplicate Elements
# ==========================================================

# Exercise: Duplicate Removal

# Membership testing with 'not in' is the standard approach here.

numbers = [2, 2, 4, 6, 3, 4, 6, 1]

unique = []

for number in numbers:
    if number not in unique:
        unique.append(number)

print(unique)



# ==========================================================
# JERRY'S NOTES (Additional Revision Points)
# ==========================================================

#! Creating Lists

"""
numbers = [1, 2, 3]

names = ["John", "Alice", "Bob"]

mixed = [10, "Python", True, 4.5]
"""


#! Accessing Elements

"""
numbers[0]

numbers[-1]

numbers[1:4]
"""


#! Common List Methods

"""
append()

insert()

remove()

pop()

clear()

sort()

reverse()

copy()

count()

index()

extend()
"""


#! Useful Built-in Functions

"""
len()

max()

min()

sum()

sorted()
"""


#! List Membership

"""
in

not in
"""


#! Mutable Property

"""
Lists are mutable.

This means we can modify them after creation.

Example:

numbers = [1, 2, 3]

numbers[1] = 20

print(numbers)

Output:

[1, 20, 3]
"""


#! Time Complexity (For Revision)

"""
Access by Index        O(1)

Append                O(1)

Search                O(n)

Insert Beginning      O(n)

Delete Beginning      O(n)
"""


#! Quick Revision

"""
Properties of Lists

✓ Ordered

✓ Mutable

✓ Allow Duplicates

✓ Can Store Mixed Data Types
"""