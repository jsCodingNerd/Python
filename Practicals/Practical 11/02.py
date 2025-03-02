def factorial_iterative(n):
    if n < 0:
        return "No factorial for negative numbers"
    
    factorial = 1
    for i in range(1,n+1):
        factorial*=i
    return factorial

num1 = int(input("Enter a number : "))
print(f"Factorial of {num1} is {factorial_iterative(num1)}")
