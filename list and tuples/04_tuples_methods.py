# tuples methods
a = (1,2,3,4,5,6,7,8,9,1,2,3,4,5)
print(a.count(3))  # returns the count of occurrences of 3
print(a.index(7))  # returns the index of the first occurrence of 7
# tuples have only two methods: count and index
# tuples are immutable, so no methods to add, remove or modify elements
# tuples can be concatenated and repeated
b = (10,11,12)
c = a + b  # concatenation
print(c)
d = a * 2  # repetition
print(d)
# tuples can be unpacked
x, y, z, *rest = a
print(x)
print(y)
print(z)
print(rest)
# tuples can be sliced
print(a[2:5])
print(a[-5 : -2])