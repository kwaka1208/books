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


assert points(7) == 4
assert points(8) == 4
assert points(3) == 2
assert total(["curry", "soup"]) == 10
assert total([]) == 0
assert total_points(["curry", "soup"]) == 6
print("All tests passed.")
