# Online shopping discount eligiblity

order_amount = float(input("Enter order amount: "))
is_premium = bool(input("Enter member(0/1): "))
is_first_time = bool(input("Enter user(0/1): "))

eligibility = (order_amount>=2000) and (is_premium) or (is_first_time);
print("Eligible: ",eligibility)