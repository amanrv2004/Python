class MovieTicket:
    cinema = "Mohini Threatre"
    
    def __init__(self,name,seat,price):
        self.name = name
        self.seat = seat
        self.price = price
        
    def show(self):
        print(self.name)
        print(self.seat)
        print(self.price)

    @classmethod
    def change_name(cls,new_name):
        cls.cinema = new_name

    @staticmethod
    def cal_gst(price):
        return price * 18/100

t1 = MovieTicket("Aman","C2",150)
t2 = MovieTicket("Ajay","C3",250)

t1.show()
t2.show()

MovieTicket.change_name("PVR")
print(t1.cinema, t2.cinema)

print(t1.cal_gst(t1.price))
print(MovieTicket.cal_gst(t2.price))


