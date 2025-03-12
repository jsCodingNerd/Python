'''Write a Python program to perform following operations on set: intersection of 
sets, union of sets, set difference, symmetric difference, clear a set. '''
set = {1,2,3,4,5,6}
set2 = {4,5,2,3,5,2,5,10}

union = set.union(set2)
print(union)
intersection = set.intersection(set2)
print(intersection)
difference = set.difference(set2)
print(difference)
symmetric = set.symmetric_difference(set2)
print(symmetric)