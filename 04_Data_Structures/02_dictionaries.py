# ==========================================================
# PYTHON BLUEPRINT
# Chapter 07 : Dictionaries
# ==========================================================


# ==========================================================
# 1. Dictionaries
# ==========================================================

"""
Dictionaries
"""

#! Dictionaries store data in Key-Value pairs.
#! Keys must be unique.


# ==========================================================
# 2. Exercise : Digits to Words
# ==========================================================

# Example: Digits to Words Exercise

phone = input("Phone: ")

digits_mapping = {
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four",
    "5": "Five",
    "6": "Six",
    "7": "Seven",
    "8": "Eight",
    "9": "Nine",
    "0": "Zero"
}

output = ""

for ch in phone:
    output += digits_mapping.get(ch, "!") + " "

print(output)



# ==========================================================
# Additional Notes
# ==========================================================

#! Creating Dictionaries

"""
student = {
    "name": "Sushant",
    "age": 19,
    "branch": "CSE"
}
"""


#! Accessing Values

"""
student["name"]

student.get("name")

student.get("city", "Not Found")
"""


#! Adding or Updating

"""
student["age"] = 20

student["college"] = "CGC"
"""


#! Removing Elements

"""
student.pop("age")

del student["branch"]

student.clear()
"""


#! Common Dictionary Methods

"""
keys()

values()

items()

get()

update()

pop()

popitem()

clear()

copy()
"""


#! Looping Through Dictionary

"""
for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)
"""


#! Why use get() ?

"""
dictionary[key]

Raises KeyError if key is missing.

dictionary.get(key)

Returns None (or a default value) if key is missing.

This makes .get() safer in many situations.
"""


#! Quick Revision

"""
Properties of Dictionaries

✓ Key-Value Pairs

✓ Mutable

✓ Ordered (Python 3.7+)

✓ Keys must be Unique

✓ Values can be Duplicated
"""