prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def points(price):
    return round(price * 0.5)


def total(order):
    result = 0
    for item in order:
        result = result + prices[item]
    return result


def total_points(order):
    result = 0
    for item in order:
        result = result + points(prices[item])
    return result


order = ["curry", "soup", "curry"]
print(f"Total: {total(order)} dollars")
print(f"Points: {total_points(order)}")
