
stack = []
while True:
    no = int(input("Enter a number : "))
    if no == 1:
        no = input("Enter elmement to push : ")
        stack.append(no)
    elif no ==2 :
        if stack:
            a = stack.pop()
            print(f"popped {a}")
        else:
            print("Stack is empty. Cannot pop.")
    elif no ==3 :
        print("Exiting the program ...")
        break
    else:
        print("Invalid input")