def linearSearch(array, target): # array = [1,2,3,4,5,6,7,8,9]
    for i in range(len(array)): # --> O(n) : n = array ka size
        if array[i] == target: # --> O(1) : ek comparison
            return i # --> O(1) : mil gaya toh index return
    return -1 # --> O(1) : nahi mila toh -1

array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target = 7 # 55 ko search karna hai

result = linearSearch(array, target)
if result == -1:
    print("Not Found") # Ye print hoga kyunki 55 list mein nahi hai
else:
    print("Element found at index no =", result)