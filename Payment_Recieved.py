# Program
# Splits a payment evenly between 3 people

total_amount = float(input("Enter the total amount received: $"))

each_share = total_amount / 3

print("Each person receives: $" + format(each_share, '.2f'))