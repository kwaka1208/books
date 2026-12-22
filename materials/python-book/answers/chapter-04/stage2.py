menu = ["curry", "ramen", "salad", "soup", "sandwich"]
prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
new_item = "udon"
new_price = 6

print("=== Price list ===")
item = menu[0]
print(f"{item}: {prices[item]} dollars")
item = menu[1]
print(f"{item}: {prices[item]} dollars")
item = menu[2]
print(f"{item}: {prices[item]} dollars")
item = menu[3]
print(f"{item}: {prices[item]} dollars")
item = menu[4]
print(f"{item}: {prices[item]} dollars")

prices[new_item] = new_price
print(f"Added: {new_item} ({prices[new_item]} dollars)")
print(f"Now {len(prices)} items")
