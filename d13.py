'''Decorators
function that receives a function as an argument
Decorator helps in modifying the function without changing it's actual code

'''


# def my_decorator(func):
#     def wrapper():
#         for i in range(5):
#             func()
#     return wrapper()

# @my_decorator
# def display():
#     print("This is a function")


'''
@abstractmethod
@staticmethod
'''

# class Students:
#     college = "jjjj"

#     @staticmethod
#     def display():
#         print("Displaying from Students")

# s1 = Students()
# s1.display()

class Parent:
    name = "Hello"

class StepParent:
    name1 = "hi"


class Child(Parent,StepParent):
    pass

c1 = Child()
print(Child.mro())
print(c1.name)
print(c1.name1)

# MRO chain  class_name.mro()