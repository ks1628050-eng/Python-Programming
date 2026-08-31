# Program to Create and view elements of a list 
a = ["Ram", "apple", 23, False, 3.09]
print(a[0])
print(a[:])

a.append(34)

print(a.pop(3))  # removes and returns the element at index 3
print(a)
print(a.index(23))  # returns the index of the first occurrence of 11
print(a.count(2))  # returns the count of occurrences of 2