#common items in list without list comprehension 
list1 = [1,2,3,4]
list2 = [4,5,6,7]
common_items = []

for item in list1:
    if item in list2:
        common_items.append(item)

print(f"The common item between two lists is { common_items}")