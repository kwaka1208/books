prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

item = input("Order: ")
while item not in prices:
    print(f"Sorry, no {item} today.")
    item = input("Order: ")

count = 0
while count < 1:
    try:
        count = int(input("How many: "))
        if count < 1:
            print("Please type 1 or more.")
    except ValueError:
        print("Please type a number.")

price = prices[item]
print(f"Total: {price * count} dollars")
print(f"Points: {round(price * 0.5) * count}")
