d1 = {'a': 100, 'b': 200, 'c':300} 
d2 = {'a': 300, 'b': 600, 'd':400}
combined_dict=d1.copy()
for key, value in d2.items():
    if key in combined_dict:
        combined_dict[key] += value
    else:
        combined_dict[key] = value

print("Practical 09 - Question 03")
print("Combinede Dictionary : ",combined_dict)
