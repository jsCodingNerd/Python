#Write a program to perform union of set
A = {1,2,4,5,}
B = {3,5,2,6}
union_set = A.union(B)
print(f"union_set:{union_set}")
intersection_set = A.intersection(B)
print(f"Intersection set : {intersection_set}")
differnce_set = A.difference(B)
print(f"Differnce set : {differnce_set}")
sym_diff = A.symmetric_difference(B)
print(f"Symmetric Differnce : {sym_diff}")
sym_diff.clear()
print("Set cleared!")