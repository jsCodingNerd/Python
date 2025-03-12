# Sample dictionary
my_dict = {'a': 5, 'b': 1, 'c': 8, 'd': 3}

# Sort dictionary by value in ascending order
ascending = dict(sorted(my_dict.items(), key=lambda item: item[1]))

# Sort dictionary by value in descending order
descending = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))

print("Original Dictionary:", my_dict)
print("Ascending Order by Value:", ascending)
print("Descending Order by Value:", descending)
 '''
Sure! Let me break it down step by step in simple terms.

### Problem: Sorting a dictionary by its **values**
A dictionary in Python stores data as key-value pairs, like this:
```python
my_dict = {'a': 5, 'b': 1, 'c': 8, 'd': 3}
```
We want to rearrange these pairs based on the **values**, not the keys. For example:
- **Ascending Order**: `{ 'b': 1, 'd': 3, 'a': 5, 'c': 8 }`
- **Descending Order**: `{ 'c': 8, 'a': 5, 'd': 3, 'b': 1 }`

---

### Code Explanation:
```python
# Sample dictionary
my_dict = {'a': 5, 'b': 1, 'c': 8, 'd': 3}
```
This is the original dictionary where:
- `a` has a value of `5`
- `b` has a value of `1`
- `c` has a value of `8`
- `d` has a value of `3`

---

#### Sorting by Values (Ascending):
```python
ascending = dict(sorted(my_dict.items(), key=lambda item: item[1]))
```

1. **`my_dict.items()`**:
   - This gives all the key-value pairs in the dictionary as a list of tuples:
     ```python
     [('a', 5), ('b', 1), ('c', 8), ('d', 3)]
     ```

2. **`sorted()`**:
   - The `sorted()` function arranges these tuples in order based on a specific condition. By default, it sorts in ascending order.

3. **`key=lambda item: item[1]`**:
   - The `key` argument tells Python what to sort by.
   - `lambda item: item[1]` means:
     - For each tuple (like `('a', 5)`), look at the second element (`5`) and sort based on that value.

4. **Result of `sorted()`**:
   - After sorting, we get this:
     ```python
     [('b', 1), ('d', 3), ('a', 5), ('c', 8)]
     ```

5. **`dict()`**:
   - Finally, we use `dict()` to convert the sorted list of tuples back into a dictionary:
     ```python
     {'b': 1, 'd': 3, 'a': 5, 'c': 8}
     ```

---

#### Sorting by Values (Descending):
```python
descending = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))
```

This is very similar to ascending order, but we add `reverse=True` to tell Python to sort in descending order.

1. **`sorted()` with `reverse=True`**:
   - This sorts the tuples by their values in descending order:
     ```python
     [('c', 8), ('a', 5), ('d', 3), ('b', 1)]
     ```

2. **`dict()`**:
   - Convert it back into a dictionary:
     ```python
     {'c': 8, 'a': 5, 'd': 3, 'b': 1}
     ```

---

#### Final Output:
```python
print("Original Dictionary:", my_dict)
print("Ascending Order by Value:", ascending)
print("Descending Order by Value:", descending)
```

- **Original Dictionary**: `{ 'a': 5, 'b': 1, 'c': 8, 'd': 3 }`
- **Ascending Order**: `{ 'b': 1, 'd': 3, 'a': 5, 'c': 8 }`
- **Descending Order**: `{ 'c': 8, 'a': 5, 'd': 3, 'b': 1 }`

---

### Why Use `lambda item: item[1]`?
The lambda function `lambda item: item[1]` helps Python focus on the **value** (second part of each tuple) while sorting. Without it, Python would try to sort based on the **keys** (the first part of each tuple).

---

I hope this makes sense now! Let me know if you want me to explain anything further. 😊

'''