number = input("Enter a number : ")
rev = number[::-1]
if rev == number:
	print(f"{number} is a palindrome.")
else:
		print(f"{number} is not a palindrome.")