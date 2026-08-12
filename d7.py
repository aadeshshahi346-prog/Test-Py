# lambda, map, filter, reduce, zip

# sum = lambda a,b : a+b
# print(sum(10,9))



list1 = [2,3,4,5,6]
list2 = ["A","B","C","D","E"]
list3 = ["F","G","H","I","J"]

# square = map(lambda a : a**2, list1)
# print(list(square))

# lt5 = filter(lambda a : a<5, list1)
# print(list(lt5))

# from functools import reduce

# red = reduce(lambda a,b : a+b, list1)
# print(red)

zipped = zip(list1,list2,list3)
print(list(zipped))