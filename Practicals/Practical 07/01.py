tuple = (23,24,244,94,534)
min = tuple[0]
max = tuple[0]
for item in tuple :
    if item < min:
        min = item
    if item > max : 
        max = item

print(f"The maximum number in the tuple is {max} and minimum number in tuple is {min}.")
    