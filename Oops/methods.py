class DeliveryBag:
    def __init__(self,owner,capacity,packets):  # run automatically
        print("A new bag is ready!")
        self.owner = owner
        self.capacity = capacity
        self.packets = packets

    def show_details(self):
        print(self.owner)
        print(self.capacity)
        print(self.packets)



bag1 = DeliveryBag("Aman",10,20)
bag2 = DeliveryBag("Amit",15,10)
bag1.show_details()
bag2.show_details()

