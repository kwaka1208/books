prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

# 第7回の注文の受け付け。関数 show_menu と show_help を作って、menu と help に答えられるようにしましょう
print("=== Northwind Lunch ===")
for item in prices:
    print(f"{item}: {prices[item]} dollars")

total = 0
item = input("Order (or done): ")
while item != "done":
    if item in prices:
        print(f"{item}: {prices[item]} dollars")
        total = total + prices[item]
    else:
        print(f"Sorry, no {item} today.")
    item = input("Order (or done): ")
print(f"Total: {total} dollars")
