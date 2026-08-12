# Reverse list using loop and slicing.
# Take string. count every appearance of the characters and display in dictionary


while True:
    choice = input("1. Reverse a list with loop\n2. Reverse a list with slicing\n3. Count characters\nAny key to exit..\n:")

    list = ["H","e","l","l","o"]
    tsil = []
    match choice:
        case '1':
            for char in range(len(list)-1,-1,-1):
                tsil.append(list[char])
            print(tsil)
        case '2':
            tsil = list[::-1]
            print(tsil)
        case '3':
            word = input("Enter a word: ")
            word = word.upper()
            counts = {} 
            for i in range(65,91):
                count = 0
                for char in range(len(word)):
                    if word[char] == chr(i):
                        count+=1
                if count > 0:
                    counts[chr(i)] = count
            print(counts)
        case __:
            break
