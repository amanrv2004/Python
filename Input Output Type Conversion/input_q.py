

product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter Quantity: "))
discount = float(input("Enter discount: "))

total = price * quantity
final = discount*total /100

print("Total Price : ", total)
print("Final after Discount Price : ", total-final)
