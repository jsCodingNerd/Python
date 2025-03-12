#Write a python program to find common items from a list.
list1 = [10,20,30,20,50]
list2 = [30,40,50,60]
common_items = list(set(list1) & set(list2))
print("Common items : ",common_items)