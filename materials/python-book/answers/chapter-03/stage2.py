menu = ["curry", "ramen", "salad", "soup", "sandwich"]
new_item = "udon"

print(f"=== Menu ({len(menu)} items) ===")
print("1. " + menu[0])
print("2. " + menu[1])
print("3. " + menu[2])
print("4. " + menu[3])
print("5. " + menu[4])

menu.append(new_item)
print("Added: " + new_item)
print(f"Now {len(menu)} items. Last: {menu[-1]}")
