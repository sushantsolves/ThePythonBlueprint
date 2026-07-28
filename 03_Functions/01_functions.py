# ==========================================================
# PYTHON BLUEPRINT
# Chapter 10 : Functions
# ==========================================================


# ==========================================================
# Functions
# ==========================================================

"""
Functions
"""

#! Functions are reusable blocks of code that perform a specific task.



# ==========================================================
# Example : Emoji Converter
# ==========================================================

"""Dictionaries with emoji convertor program"""

def convert_emojis(message):
    words = message.split(' ')      #! Split the input message into words(lists) based on spaces
    emojis = {
        ":)": "😊",
        ":(": "😔"
    }

    output = ""

    for word in words:
        output += emojis.get(word, word) + " "       # For each word, check if it's a key in the emojis dictionary. If it is, replace it with the corresponding emoji; if not, keep the original word. Then add a space after each word/emoji.

    return output


# Main execution block

user_input = input("> ")
print(convert_emojis(user_input))



# ==========================================================
# Additional Notes
# ==========================================================

#! Function Syntax

"""
def function_name(parameters):
    statements
    return value
"""


#! Types of Functions

"""
1. Built-in Functions
   print(), len(), input(), type()

2. User-defined Functions
   Functions created by programmers.
"""


#! NOTE:

"""
Functions improve

• Code Reusability

• Readability

• Maintainability

• Modularity
"""


#! Difference

"""
return

• Sends a value back to the caller.
• Ends the function.


print()

• Only displays output.
• Does not return useful data.
"""


#! Parameter vs Argument

"""
Parameter

def greet(name):

'name' is a parameter(variable during function defining).


Argument

greet("Sushant")

"Sushant" is an argument(value during calling).
"""


#! Interview Corner

"""
Q. Can a function return multiple values?

Ans.

Yes.

Python returns them as a tuple.
"""


#! Best Practice

"""
Keep every function responsible for only ONE task.

This follows the Single Responsibility Principle (SRP).
"""


#! Quick Revision

"""
def

↓

Parameters

↓

Function Body

↓

return

↓

Function Call
"""