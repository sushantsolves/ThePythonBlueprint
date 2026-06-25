"""
class Person:                       #create a class(blueprint)
    
    def __init__(self, name):       #This is a constructor method that initializes the 'name' attribute when a new instance of the Person class is created. The 'self' parameter refers to the instance being created, and 'name' is the argument passed during instantiation.
                                    #__init__ is a special method that runs automatically whenever an object is created. ex- s1 = Student("Jerry", 19) the obj will created like this if we put name and age parameter in this constructor or function(__init__)
        self.name = name    
                                    #the = name is the part where name is telling that store name data in self.name attribute. and the name on the right side is the argument passed while creating the object. 
                                    #why not my name bcz if self.name = "Sushant" then every object would have the same name.
                                    #In simple ways the self.VarName is refer to the Var of the current object.

        #__init__ is a dunder method means initialize the object. it sets the initial value of the object.

        #self refers to the current object being created. like : p1 = Person("Sushant") here self --> p1.

        #here self.name is a attribute (variables of a class)

        #This is the argument passed while creating the object.

    def talk(self):                 # Methods = The functions created inside a class.
        print(f"Hi, I am {self.name}")



person1 = Person("Sushant Raj")
person1.talk()                          #We have to call the function of class through object to run it.



#!INHERITANCE

class Mammal:
    def walk(self):
        print("walk")

class Dog(Mammal): # Inheritance: Dog inherits 'walk'
    def bark(self):
        print("bark")

class Cat(Mammal):
    pass # Uses 'pass' for empty class to satisfy interpreter
    



    





#?Working on the exercise to create a new type "Person" and there would be a function of naem and talk.

class Person:                   #Fetching kind of confusing stuff like nothing is going to be simple..
    def __init__(self, name, language):
        self.name = name
        self.language = language
    
    def talk(self):
        print(f"{self.name} speaks {self.language} language")


john = Person("Sushant", "Hindi1")
print("set 1 code")
print(john)

print("set 2 code")
john.talk()

print("set 3 code")
print(john.name)

print("set 4 code")
print(john.talk())








#Example 2:

class Student():
    def __init__(self, name, roll):
        None
        # self.name = name
        # self.roll = roll

    def score(self, name1, roll1):
        #print(f"{self.name} with roll {self.roll} scored A+ grade.")
        print(f"{name1} with roll {roll1} scored A+ grade.")



s1 = Student("Sushant" , 1)

print("Set 1")
print(s1)                   #O/P:<__main__.Student object at 0x000002072E9086E0>

print("Set 2")
#print(s1.name)              #O/P:Sushant

print("Set 3")
print(s1.score())           #Sushant with roll 1 scored A+ grade.
                            #None

print("set 4")
print(s1.score("Sush", 2))  #Sush with roll 2 scored A+ grade.
                            #Means: we can call a function inside a class with totally different attributes too.








#Experiment: 3
class Student:
    def __init__(self,name, mark1, mark2, mark3):
        self.name = name
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3

    def out_name(self):
        print("Your name is: ",self.name)
    
    def out_marks(self):
        print("Yours marks by subject is like: \nMath: {self.mark1} \nEnglish: {self.mark2} \nChemistry: {self.mark3}")

        
name1 = input("Enter your name: ")
print("Input your marks for Math, English and Chemistry respectively")

marks1, marks2, marks3 = map(int, input().split())  #or input().split()

s1 = Student(name1, marks1, marks2, marks3)
s1.out_name
s1.out_marks







class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print(f"Hello {self.name}, Your avg score is: ",sum/3)

s1 = Student('Sushant Raj', [28,29,30])
s1.get_avg()

s1.name = 'Iron Man'            #The data can be modified
s1.get_avg()

"""







# #! Que: Create a Account class with two attributes - balance , account no.
# #!      Create methods for debit, credit, and printing the balance..


# class Account:
#     def __init__(self, acc_No, balance):
#         self.acc_No = acc_No
#         self.balance = balance

#     def debit(self, amount):
#         self.balance -= amount
#         print(f"Rs. {amount} is deducted from your account no. {self.acc_No}",end = '\n\n')
#         print("Total amount: ", self.output_bal())          #same method of the class is called inside the class

#     def credit(self, amount):
#         self.balance += amount
#         print(f"Rs. {amount} is credited into your account no. {self.acc_No}", end = '\n\n')
#         print("Total amount: ", self.output_bal())

#     #def print(self):
#     #    print(f"Your current balance in your account is: {self.balance}", end = '\n\n')  or

#     def output_bal(self):
#         return self.balance



# c1 = Account(111, 10000)
# c1.print()              #O/P:Your current balance in your account is: 10000

# c1.credit(55000)

# c1.print()              #O/P:Your current balance in your account is: 65000

# c1.debit(5000)

# c1.print()              #O/P:Your current balance in your account is: 60000








# #! P1: create a class circle which create a circle of radius r and also a method for area and perimeter for it.

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         print("The area of the circle of radius {self.name} is : ",3.14*self.radius*self.randius)

#     def perimeter(self):
#         print("The perimeter of the circle of radius {self.radius} is : ", 2*3.14*self.radius)

    

# r = print("Enter the radius of the circle--")
# c1 = Circle(r)

# c1.area()
# c1.perimeter()
