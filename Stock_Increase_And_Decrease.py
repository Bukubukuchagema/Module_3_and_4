# Calculates the increase or decrease in stock value

purchase_price = float(input("Enter the purchase price per share: $"))
current_price = float(input("Enter the current stock price: $"))
quantity = float(input("Enter the quantity of shares: "))

change = (current_price - purchase_price) * quantity

if change < 0:
    print("Change in value: -$" + format(abs(change), '.2f') + " (You are losing money)")
else:
    print("Change in value: $" + format(change, '.2f'))