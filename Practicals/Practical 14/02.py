class areaofrectangelesquare:
    def area(self, length, breadth=None):
        if breadth is None:
            return f"The area of square is {length * length}"
        else:
            return f"The area of rectangle is {length * breadth}"
obj = areaofrectangelesquare() 
print(obj.area(10))
print(obj.area(10,20))