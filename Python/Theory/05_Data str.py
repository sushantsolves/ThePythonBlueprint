"""List, Tuples and Dictionaries"""
# Find Largest Number
numbers = [3, 6, 2, 8, 4, 10]
max_val = numbers[0]
for num in numbers:
    if num > max_val:
        max_val = num
print(max_val)

# Exercise: Duplicate Removal
# Membership testing with 'not in' is the standard approach here
numbers = [2, 2, 4, 6, 3, 4, 6, 1]
unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)
print(unique)





"""Dictionaries"""
#Dictionaries store data in Key-Value pairs. Keys must be unique.
#Example: Digits to Words Exercise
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
try:
    user_input = input("> ")
    print(convert_emojis(user_input))
except Exception:                           #Exception means catch almost any error that might occur in the try block.
    print("An unexpected error occurred.")
# Technical Note: Exit Code 0 indicates the programme handled the logic successfully.



#? What is this kind of try and except code is??
#! Here the try and except are the function which help program to handle the issues like if user input alphabet in age box so your program is going to crash completely but with the help of try and except the code did not completely go into error but execute the code in except part as if something wrong go under the try part. like value error in this case

#Example: Age Input with Error Handling
try:
    age = int(input("Age: "))
    risk = 20000/age
    print(risk)
except ValueError:                         #ValueError is a specific exception that occurs when a function receives an argument of the correct type but an inappropriate value. In this case, if the user inputs something that cannot be converted to an integer (like "twenty"), it will raise a ValueError, which is caught and handled by printing "Invalid input".
    print("Invalid input")
except ZeroDivisionError:                   #ZeroDivisionError is a specific exception that occurs when a function attempts to divide by zero. In this case, if the user inputs "0" for age, it will raise a ZeroDivisionError, which is caught and handled by printing "Age cannot be zero".
    print("Age cannot be zero")



