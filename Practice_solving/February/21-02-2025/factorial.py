def isfact(n):
        fact = 1
        for i in range(1,n+1):
            fact *= i
        
        return(f"The factorial of {n} is {fact}")

n = int(input("Enter a number"))
if n<=0 :
    print("Enter a positive number")
else :
    print(isfact(n))