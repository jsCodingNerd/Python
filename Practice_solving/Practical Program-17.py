#Write a Python program to find common items from two lists.
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]

# Find common elements using set intersection
common = list(set(a).intersection(set(b)))

print(common)
