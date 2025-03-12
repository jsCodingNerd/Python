#Write a program to find largest among three number
num1 = 10
num2 = 20
num3 = 30
if num1>num2 & num1>num3:
    print(f"{num1} is greatest among three numbers.")
elif num2>num3 & num2>num1:
    print(f"{num2} is greatest among three numbers.")
elif num3>num2 & num3>num1:
    print(f"{num3} is greatest among three numbers.")
    