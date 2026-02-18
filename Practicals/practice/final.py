choice = int(input("Enter your choice: "))
a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
if choice == 1:
    print(f"Addition : ",a+b)
elif choice == 2:
    print(f"Substraction : ",a-b)
elif choice == 3:
    print(f"Mul : ",a*b)
elif choice == 4:
    print(f"Div : ",a/b)
else : 
    print("Invalid Choice.")