def count_non_empty(data):
    count = 0
    for value in data.values():
        if value: # In Python, 0, "", None, [], {} are "falsy"
            count += 1
    return count

# Or using list comprehension:
def count_non_empty_short(data):
    return sum(1 for v in data.values() if v)

d1 = {"A": 1, "B": 0, "C": "hello", "D": "", "E": None, "F": [1]}
print(count_non_empty_short(d1)) # Output: 3 → 1, "hello", [1] are truthy