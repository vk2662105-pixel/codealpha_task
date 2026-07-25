# Stock Portfolio Tracker

# Dictionary of stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 300,
    "MSFT": 220,
    "AMZN": 270
}

print("STOCK PORTFOLIO TRACKER ")

# User input
stock = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

# Check stock
if stock in stocks:
    price = stocks[stock]
    total = price * quantity

    print("\nStock:", stock)
    print("Price per Share: RS.", price)
    print("Quantity:", quantity)
    print("Total Investment: RS.", total)

else:
    print("Stock not found!")