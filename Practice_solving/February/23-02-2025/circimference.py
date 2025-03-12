import math
def circle_calculations():
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference

radius = float(input("Enter the radius of the circle: "))
area, circumference = circle_calculations()
print("The area of the circle is ", area)
print("The circumference of the circle is ", circumference)