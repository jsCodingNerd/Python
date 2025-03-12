#1. Create a tuple and find the minimum and maximum number from it. 
t = (10,20,30,40)
minimum = t[0]
maximum = t[0]
for i in t:
    if(i<minimum):
        minimum = i
    elif(i>maximum):
        maximum = i

print(f"The smallest number is {minimum} and largest number is {maximum}")
