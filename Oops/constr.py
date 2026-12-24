class DeliveryBag:
    def __init__(self,owner,capacity,packets):  # run automatically
        print("A new bag is ready!")
        self.owner = owner
        self.capacity = capacity
        self.packets = packets

bag1 = DeliveryBag("Aman",10,20)
print(bag1.owner)
print(bag1.capacity)
print(bag1.packets)

bag2 = DeliveryBag("Amit",15,10)
print(bag2.owner)
print(bag2.capacity)
print(bag2.packets)















