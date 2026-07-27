# ==========================================================
# PYTHON BLUEPRINT
# Chapter 02 : Strings
# ==========================================================


# ==========================================================
# String Manipulation and Methods
# ==========================================================

"""
String Manipulation and Methods
"""

# Triple quotes for multi-line formatting
message = '''
Hi John,
Here is our first email to you.
Thank you,
The Support Team
'''
print(message)

print('''\n
Hi
My name is Sushant Raj.
''')


# ==========================================================
# Indexing and Slicing
# ==========================================================

# Indexing (0 is first, -1 is last) and Slicing [start:end]

course = 'Python for Beginners'

print(course[0])      # 'P'
print(course[-1])     # 's'
print(course[0:3])    # 'Pyt' (index 3 is excluded)
print(course[:6])     # 'Python' (index 6 is excluded)
print(course[::-2])   # the cursor starts from last value of string as negative in step case.
another = course[:]   # Creates a complete clone of the string


# ==========================================================
# Formatted Strings (f-strings)
# ==========================================================

# Formatted Strings (f-strings) for better visual context

first = 'John'
last = 'Smith'

msg = f'{first} [{last}] is a coder'

print(msg)      # John [Smith] is a coder




# ==========================================================
# Useful String Examples
# ==========================================================

#! Python methods or functions for strings which can used later as a significant and problem solving


# Example 1: use of "in" operator in very effective way.

s1 = input()
count = 0

for ch in s1:
    if ch.lower() in "aeiou":
        count += 1

print(count)



# Example 2: checking palindrome or reversing a string very easy format.

text = input()
print(text == text[::-1])




# ==========================================================
# JERRY'S NOTES (Additional Revision Points)
# ==========================================================

"""
Strings are:

1. Ordered
2. Immutable (cannot be modified after creation)
3. Iterable
"""


#! Common String Methods

"""
.upper()        -> Converts to uppercase

.lower()        -> Converts to lowercase

.title()        -> Converts first letter of every word to uppercase

.capitalize()   -> Capitalizes first letter only

.strip()        -> Removes spaces from both ends

.replace()      -> Replaces a substring

.find()         -> Returns index of first occurrence

.count()        -> Counts occurrences

.split()        -> Converts string into a list

.join()         -> Joins list into a string

.startswith()   -> Checks whether a string starts with a specific character or not

.endswith()     -> Checks whether a string ends with a specific character or word.
"""


#! Useful Operators

"""
in
not in
+
*

Examples:

"Py" in "Python"

name * 3

first + last
"""


#! Quick Revision

"""
Positive Indexing

P  y  t  h  o  n
0  1  2  3  4  5


Negative Indexing

 P  y  t  h  o  n
-6 -5 -4 -3 -2 -1
"""


#! Common Interview Question

"""
Q. Why are strings immutable?

Ans.

It improves performance,
memory optimisation,
and makes strings safer to use because
their contents cannot change accidentally.
"""