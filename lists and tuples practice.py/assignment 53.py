#53. Program to Remove items from set1 that are not common to both set1 and set2 
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

set1.intersection_update(set2)

print(set1)
