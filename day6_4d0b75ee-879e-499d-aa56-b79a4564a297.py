# while Loop
# Used when we dont know the stopping condition

# syntax:
# while condition:
#     code to be executed

# You can get infinite loop by using while loop

# a = 10
# while a>0:
#     print(a)
#     a -= 1

# while True:
#     choice = input("Enter 1 for addition, 2 for subtraction, 3 for exit: ")
#     if choice == '3':
#         break
#     num1 = int(input("Enter number 1: "))
#     num2 = int(input("Enter number 2: "))
#     match choice:
#         case '1':
#             print(f"Addition = {num1+num2}")
#         case '2':
#             print(f"SUbtraction = {num1-num2}")
#         case _:
#             print("Invalid Input")

            
# usernames = []
# while True:
#     choice = input("Enter 1 for register, 2 for login, 3 for exit:  ")
#     if choice == '3':
#         break
#     username = input("Enter your username: ")
#     password = input("Enter your password: ")
#     match choice:
#         case '1':
#             usernames.append(username)
#             print("Registration Successful")
            
#             dict_cred = {username:password}
            
#             dict_cred = {
#                 "username":username,
#                 "password":password,
#                 "balance":0
#             }
#             usernames.append(dict_cred)
#             print("Registration Successful")
#             print(usernames)
#         case '2':
#             # if username in usernames:
#             #     print("Login Successful")
#             # else:
#             #     print("Login Failed")
            
#             for cred in usernames:
#                 pass
#                 # if username in cred and cred[username] == password: # cred.get(username)
#                 #     print("Login Successful")
#                 #     break
#             else:
#                     print("Login Failed")
                    
# For else
# For else is considered as a single loop
# if break encounters in for block, it breaks the else block also
# else, it executes else block only


# For ATM menu
usernames = []
while True:
    choice = input("Enter 1 for register, 2 for login, 3 for exit:  ")
    if choice == '3':
        break
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    match choice:
        case '1':
            # dict_cred = {username:password}
            dict_cred = {
                "username":username,
                "password":password,
                "balance":0
            }
            usernames.append(dict_cred)
            print("Registration Successful")
            print(usernames)
        case '2':
            # if username in usernames:
                #     print("Login Successful")
                # else:
                    #     print("Login Failed")

            for cred in usernames:
                if cred["username"]==username and cred["password"] == password: # cred.get(username)
                        print("Login Successful")
                        while True:
                            choice = input("ENter 1 to view , 2 to add, 3 to withdraw: ")
                            match choice:
                                case '1':
                                    print(f"Current balance = {cred['balance']}")
            else:
                print("Login Failed")