# Indexing => Accessing a element from list / ordered group data type

# SLicing => Accessing group of elements from list / ordered group data type

# f-string => formatted string
# It allows us to write string and variable under same quotation mark
# we need to use 'f' at the beginning of the string
# for variable we need to write varaible name inside {}

list1 = ["Ujjwal","Neupane",1,5,8,9,"Data", ["U","J",5.5]]

# print(list1)

# Index =>  always starts from 0

# print(list1[-2])

# Slicing[start_index:end_index:step]
# end_index is always exclusive

# print(list1[1:6:3])

# print(list1[6:1:1])

# print(list1[-1:0:-2])

# print(list1[:]) # if start_index is not provided, it starts from 0 index
# if end_index is not provided, it goes to the end of the group data type



# Conditional statements
# The code block is executed under certain condition
# if else => simple if, if else, elif ladder => elif is used when we have multiple conditions
# match case => 
# loop => for => when we know the stopping condition
# while => when we dont know stopping condition



# IF ELSE

# SIMPLE IF => only if block is written, there is no else block

# if condition:
#     code to be executed
# age = int(input("Enter your age: "))
# if age > 18:
#     print("You are adult")

# IF ELSE
# age = int(input("Enter your age: "))
# if age > 18:
#     print("You are adult")
# else:
#     print("You are a kid")


# ELIF LADDER
# We use elif ladder when we have multiple conditions

# percentage = float(input("Enter your percentage: "))

# if percentage >= 90:
#     print("A+")
# elif percentage >= 80 and percentage < 90:
#     print("A")
# elif percentage >= 70 and percentage < 80:
#     print("B+")
# elif percentage >= 60 and percentage < 70:
#     print("B")
# else:
#     print("Failed")


# Nested IF ELSE

# Program to find the greates number among 3 numbers:
num1 = int(input("ENter a number: "))
num2 = int(input("ENter a number: "))
num3 = int(input("ENter a number: "))

if num1 > num2:
    if num1 > num3:
        print(f"The greatest number is {num1}")
        # print("The greatest number is ", num1, num2, " Hi how are you")
    else:
        print(f"The greatest number is {num3}")
else:
    if num2>num3:
        print(f"The greatest is {num2}")
    else:
        print(f"The greatest is {num3}")