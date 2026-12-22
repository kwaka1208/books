import csv

import lunch

# 1. 開店
lunch.show_menu()

# 2. お客さんを受け付ける
rows = []
customers = 0
sales = 0
name = input("Customer (or close): ")
while name != "close":
    total = 0
    points = 0
    item = input("Order (or done): ")
    while item != "done":
        if item == "menu":
            lunch.show_menu()
        elif item in lunch.prices:
            count = 0
            while count < 1:
                try:
                    count = int(input("How many: "))
                    if count < 1:
                        print("Please type 1 or more.")
                except ValueError:
                    print("Please type a number.")
            price = lunch.prices[item]
            amount = price * count
            print(f"{item} x {count}: {amount} dollars")
            total = total + amount
            points = points + lunch.points(price) * count
            rows.append([name, item, count, amount])
        else:
            print(f"Sorry, no {item} today.")
        item = input("Order (or done): ")
    print(f"{name}, your total is {total} dollars.")
    print(f"Points: {points}")
    print("Thank you!")
    customers = customers + 1
    sales = sales + total
    name = input("Customer (or close): ")

# 3. 閉店
print("=== Closed ===")
print(f"Customers: {customers}")
print(f"Sales: {sales} dollars")

# 4. 記録
with open("orders.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer", "item", "count", "amount"])
    for row in rows:
        writer.writerow(row)
print("Saved: orders.csv")
