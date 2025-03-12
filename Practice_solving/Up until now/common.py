#Write a python program to find common items from two list.
list1 = [1,2,3,4]
list2 = [4,5,6,7]
common_item = [item for item in list1 if item in list2]
print(f"The common elements between two lists are {common_item}")
