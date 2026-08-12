# names = ["George", "Stephen", "Fyodor"]
# name_from_user = input("Enter a name: ")

# # for name in names:
# #     if name_from_user == name:
# #         print(name_from_user, " is in the list")
# #     else:
# #         print(name_from_user, " is not in list")

# if name_from_user in names:
#     print(name_from_user, " is in list")
# else:
#     print(name_from_user, " is not in list")



dict_name = {
    "john" : "john123",
    "jim" : "jim123",
    "luke" : "luke123"
}

names = dict.keys(dict_name)
print(type(names))

name_from_user = input("Enter a name: ")

if name_from_user in names:
    print(name_from_user, " is in list")
else:
    print(name_from_user, " is not in list")
