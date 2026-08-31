class calculator:
    def __init__(self,n):
        self.n = n

    def square(self):
        print(f"the square is {self.n*self.n}")
    def cube(self):
        print(f"the cube is {self.n**3}")
    def squareroot(self):
        print(f"the squareroot is {self.n**1/2}")
    @staticmethod
    def greet():
        print("hello")

a = calculator(4)
a.square()
a.cube()
a.squareroot()
a.greet()
    
    

    

        
