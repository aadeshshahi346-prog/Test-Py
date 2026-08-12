# FIle Handling in Python

# FIle Handling FLow
# 1. Open the file => open('file_name','mode')
# 2. Perform the operation on file => read(), write()
# 3. CLose the file => close()

# modes to open a file
# r => read mode => Read the file
# w => write mode => Write in the file
# a => APpend mode => Write in the file


# Read mode
# file = open('abc.txt','r')
# content = file.read()
# file.close()
# If a file is opened in read mode, but file donot exist then it gives an error


# Write mode
# TO write in a file, we can only write either string or JSON
# file = open('abc.txt','w')
# file.write("I am a Data Scientist")
# file.close()
# If a file is opened in write mode but file donot exist, Python creates a new file
# if we open a file in write mode, it erases the previous content and only writes the new content

# Append Mode
# TO write in a file, we can only write either string or JSON
# file = open('abc2.txt','a')
# file.write("I am a data scientist")
# file.close()
# If a file is opened in append mode but file donot exist, Python creates a new file
# if we open a file in append mode, it preserver the previous content and writes the new content at last


# JSON => JavaScript Object Notation
# JSON is also warpped with {"key":"value"}
# To use JSON in Python, we need to import JSON library
import json
# dumps() => COnverts dictionary to JSON
# loads() => converts JSON to dictionary

# Login register 

def register(username, password):
    dict_creds = {username:password}
    file = open('credentials.txt','a')
    file.write(json.dumps(dict_creds)+"*")
    file.close()
    
    
def login(username, password):
    file = open('credentials.txt','r')
    content = file.read()
    file.close()
    
    list_creds = content.split("*")
    for cred in list_creds:
        if cred != "":
            dict_cred = json.loads(cred)
            if username in dict_cred and dict_cred[username] == password:
                print("Login Successful")
                break
    else:
        print("Login Failed: Invalid Credentials")
        

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if method == 'register':
        register(username, password)
    else:
        login(username, password)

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