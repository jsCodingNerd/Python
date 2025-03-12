# Write a program to calculate the factorial of a given number
def factorial(number):
    if number < 0:
        return "Factorial is not defined for negative numbers."
    elif number == 0 or number == 1:
        return 1
    else:
        result = 1
        for i in range(2, number + 1):  
            result *= i
        return result

number = int(input("Enter a number: "))
print(f"The factorial of {number} is {factorial(number)}")
