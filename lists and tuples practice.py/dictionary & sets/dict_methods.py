marks = {
    "Kedar": 95,
    "Aakash": 88,
    "Rohan": 76,
    0 :"Kedar"
}
print(marks.items())  # returns a view object of key-value pairs
print(marks.keys())  # returns a view object of keys
print(marks.values())  # returns a view object of values
marks.update({"Kedar": 91}) # updates the dictionary with key-value pairs from another dictionary
print(marks)

print(marks.get("Aakash"))  # returns the value for the specified key
print(marks["Aakash"])  # access value using key

print(marks.get("Aakash2")) # gives none
print(marks["Aakash2"]) # gives error