'''OOP => Object Oriented Programming



'''

# class Students:
#     name = "Jesus"
#     age = "108"
#     position = "Son of God"

# std1 = Students()

# print(std1.position)



# class Students:
#     def set_info(self, name, address, position):
#        self.name = name
#        self.address = address
#        self.position = position

#     def display(self):
#         print(f"Name = {self.name}")
#         print(f"Address = {self.address}")
#         print(f"Position = {self.position}")


# std1 = Students()
# std1.set_info("Jesus","heaven","Son of God")
# std1.display()


# Constructors

# __init__

class Students:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name = {self.name}")
        print(f"Age = {self.age}")

std1 = Students("Bingo",9)

std1.display()
