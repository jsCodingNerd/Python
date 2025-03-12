''' Write a program that takes three inputs: age, income, and whether the person is a student.
Determine if the person is eligible for a discount using these conditions:
1)Age must be less than 18 OR greater than 60.
2)Income must be below 30,000.
3)They must not be a student. '''

age,income,student = input("Ente age, income and whether you are a student(y/n) separated by space : ").split()
age = int(age)
income = int(income)
if(age<18 or age>60 ) and (income<30000) and (student == "n"):
    print("You are eligible for discount!")
else:
    print("You are not eligible for discount!")
