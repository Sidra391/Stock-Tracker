# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "META": 300
}

portfolio = {}
total_investment = 0

print("Available Stocks:", stock_prices)

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found! Try again.")
        continue

    qty = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate total value
for stock, qty in portfolio.items():
    total_investment += stock_prices[stock] * qty

print("\nYour Portfolio:", portfolio)
print("Total Investment Value:", total_investment)

# Save to file
save = input("Save result to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio_result.txt", "w") as file:
        file.write(f"Portfolio: {portfolio}\n")
        file.write(f"Total Investment: {total_investment}")

    print("Saved to portfolio_result.txt")
