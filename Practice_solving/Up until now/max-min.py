#wap to get largest number from the list;
list = [10,20,30,534,34,223,455564,323423,13]
minimum = list[0]
maximum = list[0]
for i in list :
    if (i < minimum):
        minimum = i
    elif(i > maximum):
        maximum = i

print(f"The maximum number is {maximum} and the minimum number is {minimum}.")