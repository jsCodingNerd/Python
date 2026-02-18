#Factorial of a given number
n = int(input("Enter a number : "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("The factorial of given number is ",fact)