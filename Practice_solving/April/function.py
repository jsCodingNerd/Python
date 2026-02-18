def caseCounter(str):
    lowercase  = 0
    uppercase  = 0
    for i in str:
        if i.islower():
            lowercase += 1
        elif i.isupper():
            uppercase += 1
    return lowercase, uppercase

print(caseCounter("Hello Prathmesh"))
