#Write a program to check if given number is even or odd using bitwise operator.
num = int(input("Enter a number : "))
if num & 1:
    print(f"{num} is odd.")
else :
    print(f"{num} is even")