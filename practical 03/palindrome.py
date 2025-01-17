def is_Palindrome(number):
    num_str=str(number)
    if num_str==num_str[::-1]:
        return True
    else:
        return False
number = int(input("Enter a number : "))
if is_Palindrome(number):
    print(f"{number} is a Palindrome")
else:
    print(f"{number} is not a Palindrome")