prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

# 同じ値段表を出すコードが、3か所にある。関数 show_menu にまとめましょう
print("=== Northwind Lunch ===")
for item in prices:
    print(f"{item}: {prices[item]} dollars")
print("Open: 11:30")

prices["soup"] = 4
print("=== Northwind Lunch ===")
for item in prices:
    print(f"{item}: {prices[item]} dollars")
print("Changed: soup")

prices["udon"] = 6
print("=== Northwind Lunch ===")
for item in prices:
    print(f"{item}: {prices[item]} dollars")
print("New: udon")
