str = "Hello World!"
uc = 0
lc = 0
for i in str:
	if i.isupper():
		uc+=1
	elif i.islower():
		lc+=1
print(f"The number of uppercase letters is {uc} and the number of lowercase letters is {lc}")

