class employee:
    
    language = "python"  # these are class attributes
    salary = 1200000

    def __init__(self): # dunder method which is automatically called
        print("i am creating an object")

    def getInfo(self):
        print(f"the language is {self.language}. the salary is {self.salary}")
      
    @staticmethod
    def greet():
        print("good morning")

Kedar = employee()
Kedar.name = "harry"
print(Kedar.name,Kedar.salary)

