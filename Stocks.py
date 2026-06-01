# Calculates the total amount invested in a stock

ticker = input("Enter the stock ticker symbol (ex: MSFT): ")
shares = float(input("Enter the number of shares: "))
cost = float(input("Enter the cost per share: $"))

amount_invested = shares * cost

print("Stock:", ticker)
print("Amount invested: $" + format(amount_invested, '.2f'))