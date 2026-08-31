class employee:
    
    language = "py"  # these are class attributes
    salary = 1200000


Kedar = employee()
print(Kedar.salary,Kedar.language)

rohan = employee()
rohan.name = "Rohan Roro Robinson" # this is a instance or object attribute
print(rohan.name,rohan.language,rohan.salary)

# here name is instance attribute and salary and language are 
# class attributes as they directly belong to the class