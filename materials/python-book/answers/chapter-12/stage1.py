prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

item = input("Order: ")
try:
    count = int(input("How many: "))
    price = prices[item]
    print(f"Total: {price * count} dollars")
    print(f"Points: {round(price * 0.5) * count}")
except ValueError:
    print("Please type a number.")
