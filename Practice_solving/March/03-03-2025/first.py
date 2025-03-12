class printValues:
    def print_values(self,*args):
        if isinstance(args[0],int) and isinstance(args[1],str):
            print(f"Integer : {args[0]}, Character : {args[1]}")
        elif isinstance(args[0],str) and isinstance(args[1],int):
            print(f"Character : {args[0]}, Integer : {args[1]}")
        else:
            print("Invalid Input")
            
printer = printValues()
printer.print_values(10,"A")
printer.print_values("A",10)

        
        

        