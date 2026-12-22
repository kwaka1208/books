import csv

prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

counts = {}
for item in prices:
    counts[item] = 0
with open("week.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        item = row["item"]
        counts[item] = counts[item] + 1

print("=== Weekly report ===")
orders = 0
sales = 0
best = ""
most = 0
for item in counts:
    money = counts[item] * prices[item]
    print(f"{item}: {counts[item]} orders, {money} dollars")
    orders = orders + counts[item]
    sales = sales + money
    if counts[item] > most:
        best = item
        most = counts[item]
print(f"Total: {orders} orders, {sales} dollars")
print(f"Best: {best}")
