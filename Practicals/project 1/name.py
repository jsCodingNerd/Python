def add(a,b):
	return a+b
def sub(a,b):
	return a-b
def mul(a,b):
	return a*b
def div(a,b):
    if b!=0:
        return a/b
    else : 
        return 'Error Division by zero'

print("Enter your choice")
print("1.Add")
print("2.Sub")
print("3.Mul")
print("4.Div")

a=int(input('Enter first number'))
b=int(input('Enter second number'))

choice = int(input("Enter your choice"))
if choice== 1 :
	result=add(a,b)
	operation="Add"
elif choice==2 :
	result=sub(a,b)
	operation="Sub"
elif choice==3 :
	result=mul(a,b)
	operation="Mul"
elif choice==4 :
	result=div(a,b)
	operation="Div"
else:
	result="Invalid Choice"
	operation=none
print(f"The result of {operation} is {result}")
