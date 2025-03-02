class printvalues:
    def print_values(self, *args):
        if len(args)==2:
            if isinstance(args[0],int) and isinstance(args[1],str):
                print(f"Integer:{args[0]}, character : {args[1]}")
            elif isinstance(args[0],str) and isinstance(args[1],int):
                print(f"Character : {args[0]} and Integer : {args[1]}")
            else : print("invalid input. Please provide an integer and a character.")
        else:
            print("Invalid number of arguments. Provide exactly two number of arguments.")

printer = printvalues()
printer.print_values(10,"A")
printer.print_values("A",10)

