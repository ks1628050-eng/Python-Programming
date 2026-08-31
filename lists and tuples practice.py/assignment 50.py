#50. Program to Update the first set with items that don’t exist in the second set
set1 = {10,20,30,40,50}
set2 = {10,20,30,40,60,70,80}

set1.difference_update(set2)
print(set1)
