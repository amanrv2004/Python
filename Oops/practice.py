class Animal:
    def __init__(self,name,type):
        self.name = name
        self.type = type

    def show(self):
        print(self.name, "->", self.type)


ani1 = Animal("Dog","Pet")
ani2 = Animal("Lion","Wild")

ani1.show()
ani2.show()