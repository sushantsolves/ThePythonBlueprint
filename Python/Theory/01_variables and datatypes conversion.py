# A simple statement calling a built-in function
print("Sushant Raj")


# Evaluating a string expression (String multiplication)
# This evaluates to a value of 10 asterisks before printing
print('*' * 10) 



"""Variables and Datatypes"""
#! --> Python is a dynamically typed language, so there is no neeed to pre defined the datatype of a variable.

price = 10              # Integer
rating = 4.9            # Float
name = 'Sushant'        # String
is_published = True     # Boolean

# The "Hospital Patient" exercise solution
full_name = 'John Smith'
age = 20
is_new = True


"""User Input and Type conversion"""
#Receiving input and string concatenation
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



