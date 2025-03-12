#Write a python program that counts number of lowercase letters and
#uppercase letters.

def casecounter(str):
    upparcase_count = 0
    lowercase_count = 0
    for char in str :
        if char.islower():
            lowercase_count+=1
        elif char.isupper():
            upparcase_count+=1
    print(f"The number of uppercase letters is {upparcase_count} and the number of lowercase letters is {lowercase_count}")

str = "Hello World!"
casecounter(str)
