class Wallet:
    def __init__(self,balance):
        self.balance = balance

w = Wallet(5000)
print(w.balance)
w.balance = 10000

print(w.balance)