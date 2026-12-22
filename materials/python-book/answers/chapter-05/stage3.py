prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

item = input("Order: ")
if item == "":
    print("Please type a menu item.")
elif item == "water":
    print("Water is free.")
elif item in prices:
    print(f"{item}: {prices[item]} dollars")
    print("Thank you!")
else:
    print(f"Sorry, no {item} today.")
print("Next, please.")
