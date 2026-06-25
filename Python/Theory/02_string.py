"""String Manipulation and Methods"""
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
My name is Sushant Raj Sharma.
''')

# Indexing (0 is first, -1 is last) and Slicing [start:end]
course = 'Python for Beginners'
print(course[0])    # 'P'
print(course[-1])   # 's'
print(course[0:3])  # 'Pyt' (index 3 is excluded)
print(course[:6])   # 'Pytho' (index 6 is excluded)
another = course[:] # Creates a complete clone of the string

# Formatted Strings (f-strings) for better visual context
first = 'John'
last = 'Smith'
msg = f'{first} [{last}] is a coder'
print(msg)      #John [Smith] is a coder






#! Python methods or functions for strings which can used later as a significant and problem solving

#Example 1: use of "in" operator in very effective way.
s1 = input()
count = 0
for ch in s1:
    if ch.lower() in "aeiou":
        count += 1
print(count)



#Example 2: checking palindrome or reversing a string very easy format.
text = input()
print(text == text[::-1])

