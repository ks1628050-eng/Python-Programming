l = [34,23,56,78,90]
print(sum(l))
print(max(l))
print(min(l))
print(len(l))
print(sorted(l))
print(l)  # original list remains unchanged
l.sort()  # sorts the list in place
print(l)
print(list(reversed(l)))  # returns a new list which is the reverse of l
print(l)  # original list remains unchanged