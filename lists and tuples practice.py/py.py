set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

a = set1.copy()
print()

b = set1.union(set2)
print()

set1.intersection(set2)
print(set1)

set1.intersection_update(set2)
print(set1)

set1.difference(set2)
print(set1)

set1.difference_update(set2)
print(set1)

c = set1.isdisjoint(set2)
print(c)

d = set1.issubset(set2)
print(d)



