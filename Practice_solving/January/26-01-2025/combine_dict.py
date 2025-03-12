d1 = {'a': 100, 'b': 200, 'c':300} 
d2 = {'a': 300, 'b': 200, 'd':400} 

combined_dict = dict(list(d1.items()) + list(d2.items()))

print("Combined Dictionary : ",combined_dict)