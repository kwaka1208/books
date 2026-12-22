prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
open_time = "11:30"

print("=== Northwind Lunch ===")
for item in prices:
    print(f"{item}: {prices[item]} dollars")
print(f"Open: {open_time}")

customers = 0
sales = 0
name = input("Customer (or close): ")
while name != "close":
    total = 0
    points = 0
    item = input("Order (or done): ")
    while item != "done":
        if item in prices:
            count = int(input("How many: "))
            price = prices[item]
            print(f"{item} x {count}: {price * count} dollars")
            total = total + price * count
            points = points + round(price * 0.5) * count
        else:
            print(f"Sorry, no {item} today.")
        item = input("Order (or done): ")
    print(f"{name}, your total is {total} dollars.")
    print(f"Points: {points}")
    print("Thank you!")
    customers = customers + 1
    sales = sales + total
    name = input("Customer (or close): ")

print("=== Closed ===")
print(f"Customers: {customers}")
print(f"Sales: {sales} dollars")
