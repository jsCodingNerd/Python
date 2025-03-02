class area:
    def area_rect(self, *args):
        if len(args)==1:
            side = args[0]
            print(f"Area of Square {side*side}")
        elif len(args)==2:
            length, breadth = args
            print(f"Area of rectangle : {length*breadth}")
        else :
            print("Invalide number of arguments. Please provide one for square or two for rectangle.")

shape = area()
shape.area_rect(3)
shape.area_rect(3,4)
