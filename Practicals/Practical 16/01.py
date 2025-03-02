#Write a python program to check for zero division error.
def checkDivision(a,b):
    try:
        result = a/b
        print(f"Result : {result}")
    except ZeroDivisionError :
        print(f"Error:Division by zero is not allowed.")    

checkDivision(10,2)
checkDivision(10,0)