#43. Program to insert and delete from dictionary
my_dict = {'Name': 'Ram', 'Age': 25, 'City': 'Bengaluru'}
print("Original Dictionary:")
print(my_dict)

my_dict['Occupation'] = 'Engineer'
print("\nAfter inserting Occupation:")
print(my_dict)

del my_dict['Age']
print("\nAfter deleting Age:")
print(my_dict)