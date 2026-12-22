prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def show_menu():
    print("=== Northwind Lunch ===")
    for item in prices:
        print(f"{item}: {prices[item]} dollars")


def show_help():
    print("Commands: menu, help, done")


show_menu()
total = 0
item = input("Order (or done): ")
while item != "done":
    if item == "menu":
        show_menu()
    elif item == "help":
        show_help()
    elif item in prices:
        print(f"{item}: {prices[item]} dollars")
        total = total + prices[item]
    else:
        print(f"Sorry, no {item} today.")
    item = input("Order (or done): ")
print(f"Total: {total} dollars")
