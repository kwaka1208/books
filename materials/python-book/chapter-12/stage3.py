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


# この下に、assert で関数のテストを書きましょう。上の関数は直しません
