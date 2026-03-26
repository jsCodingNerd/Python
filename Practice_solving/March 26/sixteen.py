num1 = [2,3]
num2 = [2,3,4]
final = num1+num2
final.sort()
n=len(final)
if(n % 2 ==0):
    median = final[n//2-1 : n//2+1] 
    print(median)