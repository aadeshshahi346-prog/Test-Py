'''
Encapsulation => __ as prefix in attributes or method 
hidden data can only be accessed from inside the class

Abstraction => main idea of abstraction is showing what is needed.
hiding implementation details

import abstractmethod from abc module ABC -> Abstract Base Class
1. parent class should inherit from ABC
2. parent class should have atleast 1 abstractmethod
3. child class should inherit from parent class
Then every child class that inherits from parent class should have abstractmethod

'''

# class Students:
#     __a = 5
#     sum = __a+5

# s = Students()
# print(s.sum)

# class Credentials:
#     def __init__(self, name, password):
#         self.name = name
#         self.__password = password

#     def __reset_password(self, old_password, new_password):
#         if self.__password == old_password:
#             self.__password = new_password
#             print("Password changed")
#         else:
#             print("Old password doesnot match")

#     def abc(self,old_password, new_password):
#         self.__reset_password(old_password,new_password)

# c1 = Credentials("Jesus","Jesus123")
# print(c1.name)
# # print(c1.password)
# c1.abc("Jesus","Jesus786")



from abc import ABC, abstractmethod

class Parent(ABC):
    name = "Daddy"

    @abstractmethod
    def Hello(self):
        print(self.name)

class Child(Parent):
    name = "Child"
    def Hello(self):
        print(self.name)

c1 = Child()
c1.Hello()