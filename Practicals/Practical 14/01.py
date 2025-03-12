class PrintStrInt:
    def display(self,a,b):
        if isinstance(a,int) and isinstance(b,str) and len(b) == 1:
            print(f"Integer: {a}, String: {b}")
        elif isinstance(a,str) and isinstance(b,int)and len(a) == 1:
            print(f"String: {a}, Integer: {b}")
        else:
            print("Invalid Input")

obj = PrintStrInt()
obj.display(10,"a")
obj.display("b",140)