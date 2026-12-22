import csv

prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
orders = [["Taro", "curry"], ["Aki", "soup"], ["Taro", "salad"], ["Mio", "ramen"]]

with open("orders.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer", "item", "price"])
    for order in orders:
        item = order[1]
        writer.writerow([order[0], item, prices[item]])
print(f"Saved {len(orders)} orders.")
