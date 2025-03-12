#Write a python program to take a number and print the sum of digit in given number.
number = int(input('Enter a number : '))
sum = 0;
while(number>0):
    digit = number % 10
    sum += digit
    number //= 10
print(f"The sum of digit of all numbers is {sum}")