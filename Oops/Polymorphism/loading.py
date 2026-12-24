class Calculator:

    # def add(self,a,b ):
    #     return a + b

    # def add(self, a, b, c):
    #     return a+b+c

    def add(self,a,b=0,c=0):
        return a+b+c

calc = Calculator()
print(calc.add(10,20))
