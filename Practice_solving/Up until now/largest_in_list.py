#Write a python program to print the largest number from the list.
list = [1,2,3,4,5]
largest = list[0]
for i in list :
    if i > largest : 
        largest = i

print(f"The largest number in the list is {largest}")
