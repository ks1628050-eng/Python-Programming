#46. Program to check whether a given key already exists in a dictionary.
my_dict = {'Name': 'Ram', 'Age': 25, 'City': 'Bengaluru'}
key_to_check = input("Enter the key to check: ")
if key_to_check in my_dict:
    print(f"Key '{key_to_check}' exists in the dictionary.")
else:
    print(f"Key '{key_to_check}' does not exist in the dictionary.")