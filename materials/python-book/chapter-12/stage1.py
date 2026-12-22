prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

# 第6回のお会計。How many: に two と打たれると、止まってしまう
item = input("Order: ")
count = int(input("How many: "))
price = prices[item]
print(f"Total: {price * count} dollars")
print(f"Points: {round(price * 0.5) * count}")
