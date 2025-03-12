#3.Write a python program to find the highest three values in a dictionary.
my_dict = {'a': 50, 'b': 200, 'c': 150, 'd': 100, 'e': 300}

highest_values = sorted(my_dict.values(), reverse=True)[:3]

print("Practical 09 - Question 05")
print("Highest 3 values:", highest_values)
