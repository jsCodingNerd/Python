def print_key_value_pairs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Example usage
print_key_value_pairs(name="Alice", age=25, city="New York")