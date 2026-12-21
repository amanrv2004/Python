age = int(input("Enter your age: "))

if age>=18:
    if age>=60:
        print("Senior citizen ticket: 150/-")
    else:
        print("Regular Ticket Price: 250/-")
else:
    print("Sorry, you are not eligible")


x = "hi"
if x:
    print("Hello")