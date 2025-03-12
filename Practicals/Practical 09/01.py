#1.Write a Python script to sort (ascending and descending) a dictionary by value. 
#1.Write a Python script to sort (ascending and descending) a dictionary by value. 
# Question Number: 1

my_dict = {"a": 10, "b": 5, "c": 15, "d": 7}

print("Original Dictionary:", my_dict)

sort_asc = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print("Ascending Order:", sort_asc)
sorted_desc = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
print("Descending Order:", sorted_desc)
sort_asc = dict(sorted(my_dict.items(), key=lambda item: item[1]))
print(f"Ascending Order : {sort_asc}")
sorted_desc = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
print(f"Descending Order : {sorted_desc}")
