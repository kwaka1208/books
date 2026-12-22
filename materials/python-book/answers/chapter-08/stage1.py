prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
open_time = "11:30"

print("=== Northwind Lunch ===")
for item in prices:
    print(f"{item}: {prices[item]} dollars")
print(f"Open: {open_time}")
