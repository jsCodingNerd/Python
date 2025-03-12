 #Write a program to take marks of 5 subject and print grades.
def marks(a,b,c,d,e):
    return ((a+b+c+d+e)/5)
percentage = marks(10,40,50,54,44)

if percentage>90:
    print("Your grade is A.")
elif percentage>80: 
    print("Your grade is B.")
elif percentage>70:
    print("Your grade is C")
elif percentage>40:
    print("Your grade is D")
else: 
    print("You have failed.")