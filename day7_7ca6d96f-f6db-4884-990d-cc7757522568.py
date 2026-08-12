# Functions in Python

# Types of Function:
# 1. Built-in functions
# => Those functioons that are predefined in Python and we just need to use them 
# Eg: print(), input(), append(), int(), str() etc

# 2. User defined functions
# => Those functions that are defined by the programmer
# to define a function, we use def

# syntax for defining a function
# def function_name(parameters):
#     block 0f code to be executed

# Parameters => The variables that receives the arguments/values
# Arguments => The values that we pass to the function

# def sum(a,b):
#     print(a-b)
    
# By only defining a function doesnot works
# We need to call the function
# to call a function, function_name(arguments)

# sum(7,10) Positional Arguments

# sum(b=7, a=10)

# Types of arguments:
# 1. Positional Arguments => The parameters that receives the arguments according to the position
# In short, positional arguemnts are known as args and represented by *

# 2. Keyword Arguments => The arguments are sent in key=value pair
# In short, keyword arguments are known as kwargs and represented by **


# def learning(*args, **kwargs):
#     print(f"Args = {args}")
#     print(f"Kwargs = {kwargs}")

# learning(1,2,4,5,"Ujjwal","Neupane","ABc",5.5, True, False, a=5,b="Data Scientist", c="abc")
# We cannot use positional arguments after keyword arguments


# Global Variable local variable
# GLobal Variable => The variable defined outside the function
# GLobal variable can be accessed from anywhere

# local Variable => The variable defined inside the function
# local variable can be accessed from inside the function only
# Once the function ends, the existance of local variable also ends

# institute = "Mindrisers"

# def display(a, b):
#     print(a)
#     print()
#     print(b)
#     print(institute)
    
# display("Ujjwal", 26)

# # print(a)
# print(institute)

    
    
# Returnable function
# The function that returns some value
# return keyword is used at last

# def sum(a,b):
#     return f"Variable = {a+b}"

# # The value is returned from where it is being called
# result = sum(10,8)
# print(result)


# # Non returnable function
# # The function that doesnot returns the value

# # Task:
# # Update calculator program , login register, atm program using loop, and functions

# def operation(method):
#     num1 = float(input("Enter number 1: "))
#     num2 = float(input("Enter number 2: "))
#     if method == "add":
#         # print(num1+num2)
#         return num1+num2
#     else:
#         print(num1-num2) # subtraction code
        

# while True:
#     choice = input("Enter 1 for addition, 2 for subtraction, 3 for exit: ")
#     match choice:
#             case '1':
#                     print(operation('add'))
#             case '2':
#                     operation('subtract')
#             case '3':
#                 print("Thank you")
#                 break
#             case _:
#                     print("Invalid Input")



usernames = []

def operation(method):
    username = input("ENter your username: ")
    password = input("ENter your password: ")
    if method == 'register':
        usernames.append({username:password})
        print("Registration Successfull")
    else:
        for cred in usernames:
            if username in cred and cred[username] == password:
                print("Logihn SUccessfull")
                break
        else:
            print("Invalid Credentials")
    
    
while True:
        choice = input("Enter 1 for register, 2 for login, 3 for exit:  ")
        match choice:
                case '1':
                    operation('register')
                case '2':
                    operation('login')
                case '3':
                    print("Thank you")
                    break
                case _:
                    print("Invalid Input")