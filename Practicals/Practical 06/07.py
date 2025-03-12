print("Q7.Write a program to select even items from the list.")
def select_even_items(lst):
    return [item for item in lst if item % 2 == 0]

my_list = [1, 2, 3, 4, 5, 6, 7, 8]
print("Original list:", my_list)
even_items = select_even_items(my_list)
print("Even items in the list:", even_items)
