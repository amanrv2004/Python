# students = int(input("Enter number of stidents: "))

# for i in range(101,101+students):
#     print("Roll Number: ",i)

# number = int(input("Enter the Number: "))
# for i in range(1,11):
#     # print(number*i)
#     print(f"{number} * {i} = {i*number}")


# number = int(input("Enter the Number: "))
# sum = 0
# for i in range(number+1):
#    if i%2 == 0:
#       sum += i
# print(sum)



base = int(input("Enter the Number: "))
expo = int(input("Enter the Number: "))
ans = 1
for i in range(1,expo+1):
   ans = ans * base

print(ans)
