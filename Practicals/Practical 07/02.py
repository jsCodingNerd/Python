#Write a python program to find repeated items in a tuple.
t = (1,2,3,4,5,6,1,2,3)
ri = []
for i in t:
    if t.count(i)>1 and i not in ri :
        ri.append(i)

print(f"The items repeated in this tuple are {ri}.")    

#the t.count is used to check number of occurances. we have set it for 1 so it will include numbers that are occuring second time.