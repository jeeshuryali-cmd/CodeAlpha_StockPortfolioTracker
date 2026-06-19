# Stock Portfolio Tracker

stocks = {
     "AAPL": 180,
     "TSLA": 250,
     "GOOGLE": 150
  }

stock_name = input("Enter stock name (AAPL/TSLA/GOOGLE): ").upper()
quantity = int(input("Enter quantity:"))

if stock_name in stocks:
    total = stocks[stock_name] * quantity
    print("Stock:",stock_name)
    print("Price per share:", stocks[stock_name])
    print("Quantity:",quantity)
    print("Total Inverstment Value =", total)
else:
    print("Stock not found!")
