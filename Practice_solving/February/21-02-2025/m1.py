#Write a python program to create a user defined module that will ask your college name and display your college name.
def college():
	college_name = input("Enter your college name : ")
	return college_name
	
def display():
	print(f"Your college name is {college_name}.")

