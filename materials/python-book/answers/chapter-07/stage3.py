prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
orders = ["curry", "ramen", "curry", "soup", "curry"]

number = 0
sales = 0
curry = 0
for item in orders:
    number = number + 1
    print(f"No.{number} {item} {prices[item]} dollars")
    sales = sales + prices[item]
    if item == "curry":
        curry = curry + 1

print(f"Orders: {len(orders)}")
print(f"Sales: {sales} dollars")
print(f"curry: {curry}")
