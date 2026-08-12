# arguments
# 1. Positional *args
# 2. Keyword arguments **kwargs => Sent in key value pair


usernames = []


def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if method == "register":
        for cred in usernames:
            if cred["username"] == username:
                print("Username already exists!")
                return

        usernames.append({
            "username": username,
            "password": password,
            "balance": 0
        })

        print("Registration Successful!")

    else:
        for cred in usernames:
            if cred["username"] == username and cred["password"] == password:
                print("Login Successful!")

                while True:
                    choice = input("1. View balance\n2. Add balance\n3. Withdraw\n4. Exit\n: ")

                    match choice:
                        case "1":
                            atm_operations("view", cred)

                        case "2":
                            atm_operations("deposit", cred)

                        case "3":
                            atm_operations("withdraw", cred)

                        case "4":
                            print("Logged out.")
                            return

                        case _:
                            print("Invalid input")

                return

        print("Registration failed")


def atm_operations(method, cred):
    if method == "view":
        print(f"Current Balance = {cred['balance']}")

    elif method == "deposit":
        amount = int(input("Enter amount to deposit: "))
        cred["balance"] += amount
        print(f"Current Balance = {cred['balance']}")

    elif method == "withdraw":
        amount = int(input("Enter amount to withdraw: "))
        if amount > cred["balance"]:
            print("Not enough to withdraw")
        else:
            cred["balance"] -= amount
        print(f"Current Balance = {cred['balance']}")


while True:
    choice = input("1. Register\n2. Login\n3. Exit\n: ")

    match choice:
        case "1":
            operation("register")

        case "2":
            operation("login")

        case "3":
            break

        case _:
            print("Invalid Input!")