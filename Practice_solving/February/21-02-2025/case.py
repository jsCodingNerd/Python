def countCase(str):
	upparcase = 0
	lowercase = 0
	for i in str:
		if i.isupper():
			upparcase+=1
		elif i.islower():
			lowercase+=1
		
	return (f"The number if upparcase letters is {upparcase} and the number of lowercase letters is {lowercase}");

str = input("Enter a string : ")
print(countCase(str))