#Write a python program to show zeroDivisionError and handle it using try and except block.
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: ")) 
try:
    result = num1 / num2
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
else:
    print(f"The result is {result}")