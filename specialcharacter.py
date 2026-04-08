string = "gaggy54@#7@875"

count =0

for char in string:
    if not char.isalnum() and not char.isspace():
        count += 1
print("Number of special characters:",count)        