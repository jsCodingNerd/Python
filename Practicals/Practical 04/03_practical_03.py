#Write a program to check largest among three number
def largest(a,b,c):
    if a>b and a>c :
        print(f"{a} is the greatest among three numbers.")
    if b>a and b>c :
        print(f"{b} is the greatest among three numbers.")
    if c>a and c>b :
        print(f"{c} is the greatest among three numbers.")

a=int(input("Enter first number : "))
b=int(input("Enter second number : "))
c=int(input("Enter third number : "))
largest(a,b,c)