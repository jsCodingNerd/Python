#Write a program to find maximum among 3 numbers using nested if else
num1 = int(input("Enter first number : "))
num2 = int(input("Enter second number : "))
num3 = int(input("Enter third number : "))

if num1>num2:
	if num2>num3:
		print(f"{num1} is the greatest.")
elif num2>num3:
	if num3>num1:
		print(f"{num2} is the greatest.")
else:
	print(f"{num2} is the greatest.")