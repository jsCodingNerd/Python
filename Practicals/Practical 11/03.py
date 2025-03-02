def case_cal(string):
    upparcase_count=0
    lowercase_count=0
    for char in string:
        if char.isupper():
            upparcase_count+=1
        elif char.islower():
            lowercase_count+=1

    print(f"The number of lower case letter is {lowercase_count} and upparcase letter is {upparcase_count}")

Enter_string = input("Enter a string : ")
case_cal(Enter_string)

    