#Write a python program to find if the given character is vowel or consonent using membersip operator.
ch = input("Enter a character : ")
if ch in 'aeiouAEIOU':
    print(f"{ch} is a vowel.")
else:   
    print(f"{ch} is a consonant.")