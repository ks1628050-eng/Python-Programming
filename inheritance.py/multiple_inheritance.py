class employee:
    company = "ITC"
    name = "default name"
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.company}")

class coder:
    language = "python"
    def printlanguage(self):
        print(f"out of all language here is your language: {self.language}")

"""class programmer:
    company = "ITC Infotech"
    def show(self):
         print(f"The name of the employee is {self.name} and the salary is {self.salary}")
    def showlanguage(self):
        print(f"the name is {self.name} and the language is {self.language} language")
"""

class programmer(employee,coder):
    company = "ITC Infotech"
    def showlanguage(self):
        print(f"the name is {self.company} and the language is {self.language} language")


a = employee()
b = programmer()

b.show()
b.printlanguage()
b.showlanguage()
