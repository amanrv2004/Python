# class DeliveryPartner:
#     def __init__(self,name,mobile,earnings):
#         self.name = name
#         self.mobile = mobile
#         self.earnings = earnings

#     def show_earnings(self):
#         print(self.earnings)





# class BikePartner(DeliveryPartner):
#     def __init__(self,name,mobile,earnings):
#         self.name = name
#         self.mobile = mobile
#         self.earnings = earnings

#     def show_earnings(self):
#         print(self.earnings)





# class CyclePartner(DeliveryPartner):
#     def __init__(self,name,mobile,earnings):
#         self.name = name
#         self.mobile = mobile
#         self.earnings = earnings

#     def show_earnings(self):
#         print(self.earnings)



class DeliveryPartner:
    def start_delivery(self):
        print("Delivery started")

    def complete_delivery(self):
        print("Delivery completed")

class BikePartener(DeliveryPartner):
    def refill_fuel(self):
        print("Fuel refilled")

partner = BikePartener()
partner.refill_fuel()
partner.start_delivery()
partner.complete_delivery()

#-----------------------



