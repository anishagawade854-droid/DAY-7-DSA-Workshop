# Method 1: clear() - modifies original dict
def empty_dict_clear(data):
   data.clear()
   return data

# Method 2: assign empty dict - creates new dict
def empty_dict_reassign(data):
   data = {}
   return data

d = {"A": 1, "B": 2, "C": 3}
d.clear()
print(d) # Output: {}