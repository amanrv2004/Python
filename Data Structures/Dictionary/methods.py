stock = {
    "Laptop":5,
    "Monitor":10,
    "Mouse":7,
    "Keyboard":8
}

# #Keys - dictionary.keys()
# print(stock.keys())
# print(stock.values())
# print(stock.items())

# #get()
# product = input("Enter product name: ")
# print(stock.get(product,f"Requested {product} not available"))

# #update

# new_stock={
#     "Mouse":15,
#     "Webcame":6
# }

# stock.update(new_stock)
# print(stock)

#copy

# a = {"Laptop":12}
# b = a
# b["Laptop"] = 50
# print(a)
# print(b)


#pop()
remove_quan = stock.pop("Monitor")
print(remove_quan)
print(stock)

