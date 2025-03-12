data = [{"saad":20},{"rehan" : 30},{"swaleha" : 40},{"swaleh1a" : 40}]
unique_value = set()
for dic in data :
	for value in dic.values():
		unique_value.add(value)

print("Unique Value : ",unique_value)