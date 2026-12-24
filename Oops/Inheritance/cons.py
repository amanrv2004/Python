class DeliveryPartner:
    def __init__(self,name,earnings):
        self.name = name 
        self.earnings = earnings

    def show_details(self):
        print(self.name)
        print(self.earnings)

class BikePartner(DeliveryPartner):
    def __init__(self, name, earnings):
        super().__init__(name,earnings)

partner = BikePartner("Aman",50000,200)
partner.show_details()

























