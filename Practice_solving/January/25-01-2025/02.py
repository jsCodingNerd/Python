#2. Write a Python program to find the repeated items of a tuple. 
exaple_tuple = ("Snickers", "KitKat", "M&M", "Twix", "Snickers", "Twix", "M&M", "Mars", "M&M", "KitKat")

item_count = {}
for candy in exaple_tuple:
    if candy in item_count:
        item_count[candy]+=1
    else:
        item_count[candy]=1

repeated_items = {}
for candy in item_count:
    if item_count[candy]>1:
        repeated_items[candy] = item_count[candy]

print("repeated candies with counts : ",repeated_items)    