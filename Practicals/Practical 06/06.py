print("Q6.Write a Python program to find common items from two lists.")
list1=[4,35,2,4,1]
list2=[4,2,5,3,45]
print("list1=[4,35,2,4,1])")
print("list2=[4,2,5,3,45]")
common_item = list(set(list1) & set(list2))
print(f"Common items {common_item}")