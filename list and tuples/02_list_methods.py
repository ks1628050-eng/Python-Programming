friends = ["apple","orange ",5,345.06,False,"Aakash","Rohan"]
print(friends)

friends.append("Kedar")  # adds at the end of the list 
print(friends)

l1 = [1,34,62,2,6,11]
#l1.sort()  # sorts the list in ascending order
#l1.reverse()  # reverses the list
#l1.insert(2, 100)  # inserts 100 at index 2
#l1.remove(6)  # removes the first occurrence of 6

print(l1.pop(3))  # removes and returns the element at index 3
print(l1)
print(l1.index(11))  # returns the index of the first occurrence of 11
print(l1.count(2))  # returns the count of occurrences of 2