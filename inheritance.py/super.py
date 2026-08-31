class employee:
    def __init__(self):
        print("construter of employee")
    a = 1

class programmer(employee):
    def __init__(self):
        print("construter of programmer")
    b = 2

class manager(programmer):
    def __init__(self):
        super().__init__()
        print("construter of manager")
        
    c = 3

o = employee()
print(o.a)#prints the a attribute
#print(o.b)#shows an error as there is no b in employee class

o = programmer()
print(o.a,o.b)

o = manager()
print(o.a,o.b,o.c)