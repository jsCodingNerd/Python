dict1 = {"one" : 1,
        "nine" : 9,
        "five" : 5}
asc = dict(sorted(dict1.items()))
dec = dict(sorted(dict1.items(),reverse=True))

print(f"Sorted by keys (ascending) : {asc}")
print(f"Sorted by keys (descending) : {dec}")
