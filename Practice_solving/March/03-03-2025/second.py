def divide_number(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "You are dividing by zero"
    
print(divide_number(10,2))
print(divide_number(10,0))
print(divide_number(10,5))