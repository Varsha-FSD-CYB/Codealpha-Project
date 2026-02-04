stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total_value = 0

n = int(input("How many stocks do you want to add? "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if name in stock_prices:
        value = stock_prices[name] * quantity
        total_value += value
        print("Added:", name, "Value:", value)
    else:
        print("Stock not found")

print("Total investment value:", total_value)

with open("portfolio.txt", "w") as file:
    file.write("Total investment value: " + str(total_value))

