'''
File Handling

r-> read
w-> write
a-> append

file = open('abc.txt','r')
content = file.read()
file.close()

file = open('abc.txt', 'w')
file.write("")
file.close()

'''


while True:
    choice= input("1. Write\n2. Read\nPress any key to exit\n:")
    fname = input("Enter file name: ")
    
    match choice:
        case '1':
            file = open(fname+'.txt', 'w')
            text = input("Enter text: ")
            file.write(text)
            print("Success")
        case '2':
            file = open(fname+'.txt', 'r')
            content = file.read()
            print(content)
        case _ :
            break



'''

JSON {"key":"value"}
dumps() => converts dictionary to json
loads() => converts json to dictionary

'''