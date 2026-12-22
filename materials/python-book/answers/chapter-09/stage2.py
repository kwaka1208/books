prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def show_menu():
    print("=== Northwind Lunch ===")
    for item in prices:
        print(f"{item}: {prices[item]} dollars")


show_menu()
print("Open: 11:30")

prices["soup"] = 4
show_menu()
print("Changed: soup")

prices["udon"] = 6
show_menu()
print("New: udon")
