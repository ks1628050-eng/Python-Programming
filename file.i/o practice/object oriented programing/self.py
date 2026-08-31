class employee:
    
    language = "python"  # these are class attributes
    salary = 1200000

    def getInfo(self):
        print(f"the language is {self.language}. the salary is {self.salary}")
      
    @staticmethod
    def greet():
        print("good morning")

Kedar = employee()
Kedar.language = "javascript"
#Kedar.getInfo()
employee.getInfo(Kedar)

Kedar.greet()

