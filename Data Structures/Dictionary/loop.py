stock = {
    "Laptop":5,
    "Monitor":10,
    "Mouse":7,
    "Keyboard":8
}

# total = 0
# for product in stock:
#     quantity = stock[product]
#     total+=quantity
# print(total)

count = 0
for product in stock:
    quantity = stock[product]
    if(quantity<=5):
        count+=1

print(count)