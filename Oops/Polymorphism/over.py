class Cart:
    def __init__(self,total):
        self.total = total

    def __add__(self,other):
        return self.total + other.total




c1 = Cart(500)
c2 = Cart(300)
print(c1 + c2)











    