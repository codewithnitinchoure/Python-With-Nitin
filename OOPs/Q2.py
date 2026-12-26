class calculator():
    def __init__(self,n):
        self.n = n


    def square(self):
        print(F"The square is {self.n*self.n}")


    def cube(self):
        print(F"The cube is {self.n*self.n*self.n}")

    def cuberoot(self):
        print(F"The cuberoot is {self.n**1/2}")
    


a = calculator(4)
a.square()
a.cube()
a.cuberoot()
