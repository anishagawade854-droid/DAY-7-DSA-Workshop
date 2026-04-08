def sort_dict(data, by="key", reverse=False):
    if by == "key":
        return dict(sorted(data.items(), key=lambda x: x[0], reverse=reverse))
    elif by == "value":
        return dict(sorted(data.items(), key=lambda x: x[1], reverse=reverse))

d = {"C": 3, "B": 2, "A": 1}

print(sort_dict(d, by="key")) # Ascending by Key → {'A': 1, 'B': 2, 'C': 3}
print(sort_dict(d, by="value")) # Ascending by Value → {'A': 1, 'B': 2, 'C': 3}
print(sort_dict(d, by="value", reverse=True)) # Descending by Value → {'C': 3, 'B': 2, 'A': 1}