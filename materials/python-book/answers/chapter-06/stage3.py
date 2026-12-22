prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

item = input("Order: ")
count = int(input("How many: "))
price = prices[item]
total = price * count
points = round(price * 0.5) * count
print(f"Total: {total} dollars")
print(f"Points: {points}")

paid = int(input("Paid: "))
if paid < total:
    print(f"Not enough. {total - paid} dollars short.")
else:
    print(f"Change: {paid - total} dollars")
