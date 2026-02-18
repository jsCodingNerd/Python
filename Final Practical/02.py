#Write a menu driven program.
a=int(input("Enter first number : "))
b=int(input("Enter second number : "))
choice = int(input("Enter your choice : "))
if choice == 1:
	print("Addition : ",a+b)
elif choice == 2:
	print("Substraction",a-b)
elif choice == 3:
	print("Multiplication : ",a*b)
elif choice == 4:
	print("Division : ",a/b)
else :
	print("Wrong Input")