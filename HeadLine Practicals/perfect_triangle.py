a,b,c = map(int,input("Enter three integers divided by space : ").split())
if (a+b>c) and (b+c>a) and (a+c>b):
    print("The given numbers can form a perfect triangle.")
else : 
    print("The given numbers can't form a perfect triangle.")