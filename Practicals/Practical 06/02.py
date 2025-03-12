print("Q2. Write a program that takes a list of numbers as input and returns the multiplication of all the elements in the list.")
def multiply_elements(lst):
    result = 1
    for num in lst:
        result *= num
    return result

# Example usage
my_list = [1, 2, 3, 4, 5]
product = multiply_elements(my_list)
print(f"The multiplication of all elements in the list is: {product}")
