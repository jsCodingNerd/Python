s = {1,2,3,4,5}
min = float('inf')
max = float('-inf')
for i in s :
    if i < min :
        min = i
    if i>max :
        max = i

print(f"The maximum value is {max} and the minimum value is {min}.") 
