#Write a program to check whether a given number is a even or odd number using bitwise operator.
num = int(input("Enter a number : "))
if num & 1 :
	print(f"{num} is an odd number.")
else:
	print(f"{num} is an even number.")