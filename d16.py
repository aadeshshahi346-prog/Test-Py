# class Student:
#     name = "School"

#     def __init__(self, name, gender):
#         self.name = name
#         self.gender = gender

#     def display(self):
#         print(self.name)
#         print(self.gender)

#     def __str__(self):
#         return "Printed"

# s1 = Student("Bro", "female")
# s1.display()
# print(s1)

'''
LMS
Create, Visit
'''

class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author

    def display(self):
        print(self.name)
        print(self.author)

class Ebook(Book):
    def __init__(self, name, author, size):
        super().__init__(name, author)
        self.size = size

    def display(self):
        super().display()
        print(self.size)

b1 = Book("Crime and punishment", "Dothesky")
# b1.display()
eb1 = Ebook("Man who fell from grace along with the sea", "hks", "80MB")
# eb1.display()

class LMS:
    books = []

    def __init__(self, name, address):
        self.name = name
        self.address = address

    # method to add

    def add(self, book):
        self.books.append(book)
        print(f"{book.name} added successfully!")

    # method to search

    def search_book(self):
        book_name = input("Search: ")
        for book in self.books:
            index = self.books.index(book)
            print(f"{book_name} found at index {index}")
            break
        else:
            print("Not found")

    # method to remove

    def remove_book(self):
            book_name = input("Remove: ")
            for book in self.books:
                self.books.remove(book)
                print(f"{book_name} removed")
                break
            else:
                print("Not found")

    # method to get

    def display(self):
        for book in self.books:
            print(f"Name = {book.name}")
            print(f"Author = {book.author}")

            if "Ebook" in str(book):
                print(f"Size = {book.size}")
            print()

lm1 = LMS("Me","Here")
lm1.add(b1)
lm1.add(eb1)
lm1.display()