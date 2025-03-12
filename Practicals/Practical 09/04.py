#Write a python program to print all unique value in Dictionary..
data = [{"V":"S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"}, 
        {"VII":"S005"}, {"V":"S009"}, {"VIII":"S007"}] 
unique_value = set()
for dictionary in data:
    for value in dictionary.values():
        unique_value.add(value)
print("Practical 09 - Question 04")
print("Unique Values : ",unique_value)