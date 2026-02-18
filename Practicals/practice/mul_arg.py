def sum1(*a):
    return sum(a)

numbers = list(map(int,input("Enter the list of numbers: ").split()))
print(sum1(*numbers))