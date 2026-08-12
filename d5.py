# usernames = []
# while True:
#     choice = input("1. Register\n2. Login\n3. Exit\n: ")
#     if choice == '3':
#         break
#     username = input("Enter username: ")
#     password = input("Enter password: ")
#     match choice:
#         case '1':
#             # usernames.append(username)
#             dict_cred = {username:password}
#             usernames.append(dict_cred)
#             print("Registered")
#         case '2':
#             for cred in usernames:
#                 if username in cred and cred[username]==password:
#                     print("Login successful")
#                     break
#             else:
#                 print("Login failed")



usernames = []
while True:
    choice = input("1. Register\n2. Login\n3. Exit\n: ")
    if choice == '3':
        break
    
    match choice:
        case '1':
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            dict_cred = {
                "username":username,
                "password":password,
                "balance":0
            }
            usernames.append(dict_cred)
            print("Registration Successful")
            print(usernames)
        case '2':
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            for cred in usernames:
                if cred["username"]==username and cred["password"] == password:
                        print("Login Successful")
                        while True:
                            choice = input("1. View balance\n2. Add balance\n3. Withdraw\n4. Exit\n: ")
                            if choice == '4':
                                break
                            match choice:
                                case '1':
                                    print(f"Current balance = {cred['balance']}")
                                case '2':
                                    addBal = int(input("Enter amount to deposit: "))
                                    cred['balance'] = cred['balance']+addBal
                                    print(f"Current balance = {cred['balance']}")
                                case '3':
                                    witBal = int(input("Enter amount to withdraw: "))
                                    if cred['balance'] < witBal:
                                        print("Not enough to withdraw")
                                    else:
                                        cred['balance'] = cred['balance']-witBal

                                    print(f"Current balance = {cred['balance']}")
                                case _ :
                                    print("Invalid input")
                        break
            else:
                print("Login Failed")

        case _ :
            print("Invalid input")
