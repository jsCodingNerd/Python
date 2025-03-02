import math

def calculate_circle_properties(radius):
    # Calculate area
    area = math.pi * radius ** 2
    
    # Calculate circumference
    circumference = 2 * math.pi * radius
    
    return area, circumference

# Input the radius from the user
radius = float(input("Enter the radius of the circle: "))

# Calculate area and circumference
area, circumference = calculate_circle_properties(radius)

# Display the results
print(f"The area of the circle is: {area:.2f}")
print(f"The circumference of the circle is: {circumference:.2f}")
