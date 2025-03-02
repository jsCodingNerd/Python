def count_case_letter(String):
    upparcase_count = 0
    lowercase_count = 0

    for char in String:
        if char.isupper():
            upparcase_count+=1
        elif char.islower():
            lowercase_count+=1

    print(f"The number of upparcase letters is {upparcase_count} and the number of lowercase letter is {lowercase_count}")

Sample_String = input("Enter a String : ")
count_case_letter(Sample_String)