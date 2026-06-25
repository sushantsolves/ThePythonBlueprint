"""
#! Q1: write a program to print hello world
print("Hello World")



#! Q2: write a program to perform arithmetic operation of a numbers.
num1 = int(input("Enter your first number: "))
num2 = int (input("Enter your second number: "))

#division
print(f"The floor division of the {num1} and {num2} is :",num1//num2)
print(f"The modular division of {num1} and {num2} is: ", num1 % num2)
print(f"The main division of the {num1} and {num2} is: ", num1/num2)

#add and sub
print("The addition and subtraction of {num1} and {num2} is ",num1 + num2, " and ",num1 - num2)

#multiplication and power
print("The multiplication and power of {num1} and {num2} is ", num1*num2, " and ", num1**num2)



#! Q3: Write a python program to find area of a triangle.
base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))

area = 0.5*base*height

print("The area of the triangle is: ", area)



#! Q4: Program to swap value of two variable without using third.
a,b = map(int, input("Enter both values: ").split())

print(a,b)

a = a + b
b = a - b
a = a - b
print(a,b)



#! Q5: Program to generate a randow number.
import random
print(f"Random Number: {random.randint(1,100)}  \n")



#! Q6: Program of conversion from km to miles or miles to km.
#0.621371 miles = 1km
dist = list(input("Enter the distance along with the unit(km/miles): ").split())

if dist[1] == "km":
    print("The distance in miles is: ", float(dist[0])*0.621371)

if dist[1] == "miles":
    print("The distance in kilometers is: ", float(dist[0])/0.621371)

    

#! Q7: Program to print a calender of the upto date month.
import calendar

year = int(input("Enter year: "))
month = int(input("Enter month: "))

cal = calendar.month(year, month)

print(cal)




#! Q8: Program to solve the quadratic equation.
import math

a = float(input("Enter the coefficient of x2 or number at the place of a: "))
b = float(input("Enter the coefficient of x or number at the place of b: "))
c = float(input("Enter the constant value or number at the place of c: "))

#discriminant
#D = ((b**2)-4*a*c)**0.5   or we can do for which we imported the math module here
D = math.sqrt((b**2)-4*a*c)

root1 = (-(b) + D)/2*a
root2 = (-(b) - D)/2*a

print("The roots of the quadratic equation are ", root1, " and ", root2)



#! Q9: Program to check out a leap year.
year = int(input("Enter the year: "))

if year%400 == 0 or year%4 == 0:
    print("It's a leap year")

# elif year%4 == 0:
#     print("It's a leap year")

else:
    print("It is not a leap year")



#! Q10: Program to check whether the prime number.
num = int(input("Enter your number: "))
prime = True

for i in range(2,int(num/2)):
    if num%i == 0:
        prime = False
        break
    else:
        pass

if prime:
    print("It is a prime")
else:
    print("It is not a prime.")



#! Q11: Program to print all the prime numbers in a interval.
interval = list(map(int, input("Enter your interval: ").split()))
print(type(interval[0]))

prime = False
for i in range(interval[0], interval[1]+1):
    for j in range(2,i):
        if i%j == 0:
            prime = False
            break
        else:
            prime = True
    if prime:
        print(f"{i} is a prime.")
    else:
        print(f"{i} is not a prime.")



#! Q12: Program to find a factorial of the number.
num = int(input("Enter your number: "))
ans = 1

for i in range(1, num+1):
    ans = ans*i

print(ans)



#! Q13: Multiplication Table of a number.
num = int(input("Enter your number: "))

for i in range(1,11):
    print(f"{num} x {i} = ", num*i)



#! Q14: Program for fibonacci series.
num = int(input("Enter the number: "))

nth=0
n1, n2 = 0, 1

if num <= 0:
    print("Enter a positive number")
elif num == 1:
    print("1")
else:
    for i in range(0,num):   #for number of times to repeat the fibonacci
        print(n1, end = " ")
        nth = n1 + n2
        n1 = n2
        n2 = nth


#! above question using while loop.
num = int(input("Enter the number of times: "))

nth, n1, n2 = 0, 0, 1
count = 1

if num <= 0:
    print("Enter a positive integer.")
elif num == 1:
    print("1")
else:
    while count <= num:
        print(n1, end= " ")
        nth = n1 + n2
        n1  = n2
        n2 = nth

        count += 1  #the most important line otherwise the code will run in infinite loop.
        
        
"""

#! Q SR: Is the else loop can be used with the while loop ??
a = 1
while a<5:
    print("Value and loop is ",a)
    a = a+1

else:
    print("The else loop is run")


