# ==========================================================
# PYTHON BLUEPRINT
# Chapter 05 : Loops (types: for and while)
# ==========================================================


# ==========================================================
# 1. While Loop
# ==========================================================

"""
Iteration: While Loop
"""

# A while loop executes as long as the given condition remains True.



# ==========================================================
# Car Game (Mini Project)
# ==========================================================

# Car Game with DRY implementation

command = ""
started = False

while True:

    command = input("> ").lower()       # DRY: Normalise input once

    if command == "start":

        if started:
            print("Car is already started!")

        else:
            started = True
            print("Car started...")

    elif command == "stop":

        if not started:
            print("Car is already stopped!")

        else:
            started = False
            print("Car stopped.")

    elif command == "help":

        print("""
start - to start the car
stop - to stop the car
quit - to quit
        """)

    elif command == "quit":
        break

    else:
        print("I don't understand that...")



# ==========================================================
# JERRY'S NOTES (Additional Revision Points)
# ==========================================================

"""
Loops are used when we want to execute a block of code
multiple times.
"""


#! Types of Loops in Python

"""
1. while loop

2. for loop
"""


#! while Loop Syntax

"""
while condition:
    statement
"""


#! Infinite Loop

"""
while True:

    print("Running...")
"""

# An infinite loop keeps executing forever unless it encounters
# a break statement or the program is manually stopped.



#! break Statement

"""
Terminates the nearest loop immediately.
"""

# Example

"""
while True:

    command = input()

    if command == "quit":
        break
"""



#! continue Statement

"""
Skips the remaining code of the current iteration
and moves to the next iteration.
"""

# Example

"""
for i in range(5):

    if i == 2:
        continue

    print(i)
"""



#! pass Statement

"""
Used as a placeholder.

It allows you to write empty blocks of code
without causing a syntax error.
"""

# Example

"""
for i in range(5):
    pass
"""



#! DRY Principle

"""
DRY = Don't Repeat Yourself

Our Car Game is a great example of DRY because

command = input("> ").lower()

is written only once.

Without DRY, we would need to call input()
inside every condition, making the code repetitive.
"""



#! Quick Revision

"""
while

↓

Condition True

↓

Execute Block

↓

Condition Again

↓

False ?

↓

Exit Loop
"""