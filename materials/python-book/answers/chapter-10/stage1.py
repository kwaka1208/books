prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def points(price):
    return round(price * 0.5)


for item in prices:
    print(f"{item}: {points(prices[item])} points")
