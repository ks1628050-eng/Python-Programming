marks = {
    "Kedar": 95,
    "Aakash": 88,
    "Rohan": 76,
}
print(marks, type(marks))
print(marks["Kedar"])  # access value using key
# dictionaries are mutable
marks["Rohan"] = 82  # update value
marks["Sanket"] = 91  # add new key-value pair
print(marks)
# marks.clear()  # removes all key-value pairs
# del marks  # deletes the dictionary entirely
# dictionaries cannot have duplicate keys
# keys must be immutable types (strings, numbers, tuples)
# dictionaries have various methods
#it is unordered collection of key-value pairs
# dictionaries can be nested
#it  is used to store data values like a mapping
# dictionaries are faster than lists for lookups
# it is indexed by keys

d = {} # empty dictionary