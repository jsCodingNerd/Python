#Write a python program to perform following operations of set - [intersection, union, symmetrc difference, clear a set]

a = {1,2,3,4,5}
b = {5,6,7,8,9}

intersection = a.intersection(b)
print("Intersection of set : ",intersection)

union = a.union(b)
print("Union of set : ",union)

symmetric_difference = a.symmetric_difference(b)
print("symmetric difference of set : ",symmetric_difference)

symmetric_difference.clear()
print("clear the set : ",symmetric_difference)