prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
orders = ["curry", "soup", "curry", "ramen", "soup", "curry"]

counts = {}
for item in prices:
    counts[item] = 0
for item in orders:
    counts[item] = counts[item] + 1

for item in counts:
    print(f"{item}: {counts[item]}")
