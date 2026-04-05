# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 200
}

# User input
stock_name = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

# Check stock
if stock_name in stock_prices:
    price = stock_prices[stock_name]
    total_investment = price * quantity

    print("Stock:", stock_name)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total Investment:", total_investment)

    # Try saving file
    try:
        with open("portfolio.txt", "w") as file:
            file.write("Stock: " + stock_name + "\n")
            file.write("Price: " + str(price) + "\n")
            file.write("Quantity: " + str(quantity) + "\n")
            file.write("Total Investment: " + str(total_investment))

        print("Data saved in portfolio.txt")

    except:
        print("File saving not allowed in this online compiler")

else:
    print("Stock not found")