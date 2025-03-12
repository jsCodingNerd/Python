number = int(input("Q7.Enter a number : "))
sum = 0
while number!=0:
    digit=number%10
    sum+=digit
    number=number//10
print(sum)        