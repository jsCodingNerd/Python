#Write a python program to find smallest number from the list.
list = [1576824,5456,6465,334,23244,6664]
smallest = list[0]
for i in list:
    if i < smallest : 
        smallest = i

print(f"The smallest number is the list is {smallest}.")