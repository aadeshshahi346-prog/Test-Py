# match case
# first we match the varibale, we match the case and only the matched case is executed

# choice = input("Enter 1 for addition, 2 for subtraction: ")
# num1 = int(input("Enter num 1: "))
# num2 = int(input("Enter num 2: "))
# match choice:
#     case '1':
#         print(f"Addition = {num1+num2}")
#     case '2':
#         print(f"Subtraction = {num1-num2}. Hi I am Ujjwal")
#         # print("subtraction = ", num1-num2,"Hi I am Ujjwal")
#     case _:
#         print("Invalid Input")


# LOOP
# It is used when we need to execute same block of code repeteadly

# Types => for while
# for => When we know the number of iterations (start and stop condition)
# while => WHen we dont know the no of iterations

# Syntax of for loop
# for iterator in iterable:
#     code to be executed

# iterator = The variable that stores the data of current iteration
# iteration = One complete cycle of loop
# iterable = Group data type where the loop runs

# EG:
# list1 = [1,2,3,4,5,"Ujjwal","Neupane"]

# for i in list1:
#     print(i)
    
# range() => Generates the sequence of numbers
# range(start_value, end_value, step)
# range() doesnot allow floating numbers, only takes integer
# in range(), the end_value is always exclusive

# If only one value is provided in range(), it is for env_value, start_value is 0
# for i in range(5):
#     print(i)

# if 2 values are passed, first is for start_value, 2nd is for end_value
# for i in range(5,15):
#     print(i)

# The thord value is for step
# for i in range(5,15,3):
#     print(i)


# for i in range(5):
#     print("Ujjwal Neupane")


# break and continue

# break
# When break encounters, it exits from the current loop
# continue
# When continue encounters, it skips the current iteration but donot exits the loop

# for i in range(10):
#     if i == 6:
#         break
#     else:
#         print(i)

# for i in range(10):
#     if i == 6:
#         continue
#     else:
#         print(i)

for i in range(5):
    for j in range(2):
        if j == 1:
            break
        print(i,j)