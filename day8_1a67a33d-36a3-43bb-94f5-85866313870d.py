# Lambda function => Function in one line
# lambda keyword is used to define a lambda function
# lambda is also known as nameless function => name is not required to define a function
# lambda returns the value in default
# def sum(a,b):
#     return a+b
# print(sum(5,10))
# Syntax: name = lambda parameters: operation
# name(arguments)

# sum = lambda a,b : a/b if b != 0 else "Cannot divide by 0"
# print(sum(10,0))
# sum(10,5)


# map function
# map applies the function to every element of a group data type

list1 = [2,4,6,8,10]
# # SYntax : map(function, group_data_type)

# result = map(lambda x: x**2,list1)
# print(list(result))

# filter function
# filters the element of a group data type
# Syntax : filter(function, group_data_type)
# result = filter(lambda x:x>5, list1)
# print(tuple(result))

# reduce function
# Reduces the group data type into a single value
from functools import reduce
# syntax: reduce(function, group data type)

# result = reduce(lambda x,y:x+y, list1)
# print(result)

# zip function
# combines multiple lists into a tuple in an element wise order
# Zip expects a homogeneous list

# list1 = ["Ujjwal","Ram","Sita","Hari", "Sabin"]
# list2 = ["Computer","Physics","Maths","Science"]
# list3 = [98,96,99,95]
# # Syntax: zip(list1, list2, list3, ...)
# result = zip(list1, list2, list3)
# print(tuple(result))



# List Comprehension
# using python keywords inside list
# list1 = [" Even " if i%2==0 else " Odd " for i in range(100)]
# print(list1)


# list1 = ["Ujjwal","Ram","Sita","Hari"]
# list2 = [98,96,99,95]
# dict = {key:value for key,value in zip(list1,list2)}
# print(dict)