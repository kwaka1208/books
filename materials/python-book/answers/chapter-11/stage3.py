import csv


def points(price):
    return round(price * 0.5)


orders = 0
sales = 0
total_points = 0
with open("day1.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        price = int(row["price"])
        orders = orders + 1
        sales = sales + price
        total_points = total_points + points(price)

print(f"Orders: {orders}")
print(f"Sales: {sales} dollars")
print(f"Points: {total_points}")
