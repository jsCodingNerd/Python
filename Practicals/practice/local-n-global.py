c = 10
def func():
    global c
    d = 11
    print(f"{c} is from a global variable")
    print(f"{d} is from a local variable")

func()
