# Stock Portfolio Tracker

portfolio = {}

# Number of stocks
n = int(input("Enter number of stocks: "))

# Input stock details
for i in range(n):
    stock_name = input("\nEnter stock name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price per stock: "))

    portfolio[stock_name] = {
        "quantity": quantity,
        "price": price
    }

# Display portfolio
print("\n----- Portfolio Summary -----")

total_investment = 0

for stock, details in portfolio.items():
    quantity = details["quantity"]
    price = details["price"]

    investment = quantity * price
    total_investment += investment

    print(f"\nStock: {stock}")
    print(f"Quantity: {quantity}")
    print(f"Price per Stock: ₹{price}")
    print(f"Total Value: ₹{investment}")

print("\n-----------------------------")
print(f"Total Portfolio Value = ₹{total_investment}")
file = open("portfolio.txt", "w", encoding="utf-8")

file.write("Stock Portfolio Summary\n")
file.write(f"Total Portfolio Value = ₹{total_investment}")

file.close()

print("\nPortfolio saved to portfolio.txt") 