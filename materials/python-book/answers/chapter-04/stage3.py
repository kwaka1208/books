prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

item = "curry"
price = prices[item]
print(f"{item}: {price} dollars")

old_price = prices["soup"]
prices["soup"] = 4
new_price = prices["soup"]
print(f"soup: {old_price} -> {new_price} dollars")
print(f"Items: {len(prices)}")
