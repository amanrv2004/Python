students = ["Aman","Ajay","Rahul"]

#append
students.append("Neha")
print(students)

#extend
m = [1000,2000,3000]
t = [4000,5000]
sales_data = m+t
print(sales_data)       #[1000, 2000, 3000, 4000, 5000]

#so do this
m.extend(t)
print(m)        #[1000, 2000, 3000, 4000, 5000]

#and other way 
m.append(t)
print(m)        #[1000, 2000, 3000, [4000, 5000]]


#insert

products = ["Laptop","Mouse","Keyboard"]
products.insert(1,"Monitor")
print(products)      #['Laptop', 'Monitor', 'Mouse', 'Keyboard']


#remove
products.remove("Mouse")
print(products)         #['Laptop', 'Monitor', 'Keyboard']



#Pop
orders = ["Pizza","Berger","Pasta"]
completed = orders.pop(0)
print(orders)
print(completed)







