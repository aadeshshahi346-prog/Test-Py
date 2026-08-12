choice = int(input("Enter \n1. Addition \n2. Substraction\n3. Multiplication\n4. Division\n5. Exit\n:"))
while True:
    if choice == '5':
        break
    n1 = int(input("Enter a number: "))
    n2 = int(input("Enter a number: "))

    match choice:
        case 1:
            print(f"Answer: {n1+n2}")
        case 2:
            print(f"Answer: {n1-n2}")
        case 1:
            print(f"Answer: {n1*n2}")
        case 2:
            print(f"Answer: {n1/n2}")
        case _:
            print("Invalid")


# listEx = [1,2,3,5,7,"Soil"]

# for i in listEx:
#     print(i)

# for i in range(6):
#     if i==3:
#         pass
#     print(i)