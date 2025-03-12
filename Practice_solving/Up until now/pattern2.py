n = 4
for i in range(n):
    print(" "*(2*i),end=" ")
    for j in range(2*(n-i)-1):
        print("1" if j%2 == 0 else "0", end = " ")
    print()