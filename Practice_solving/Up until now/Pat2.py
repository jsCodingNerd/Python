#Pat2
rows = 4
for i in range(rows):
    print(" "*(2*i), end = " ")
    for j in range(2*(rows-i)-1):
        print("1" if j%2 == 0 else "0" , end = " ")
    print()