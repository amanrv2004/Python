from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self):
        pass

class UPI(Payment):
    def pay(self):
        print("Payment through UPI")


class Card(Payment):
    def pay(self):
        print("Payment through Card")

class Wallet(Payment):
    pass

p1 = UPI()
p2 = Card()
p3 = Wallet()


p1.pay()
p2.pay()
p3 = Wallet()
p1.pay()
p2.pay()

















