#Write a program to interchange tuple
def func(tup1,tup2):
	new_tup1 = tup2
	new_tup2 = tup1
	return new_tup1, new_tup2
	
tup1 = tuple(input("Enter first tuple(separated by comma): ").split(","))
tup2 = tuple(input("Enter second tuple(separated by comma): ").split(","))

r_tup1,r_tup2 = func(tup1,tup2)

print("Interchanged Tuples : ")
print("Tuple 1 : ",r_tup1)
print("Tuple 2 : ",r_tup2)