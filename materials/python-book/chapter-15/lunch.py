"""Northwind Lunch の部品（モジュール）。"""

prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def points(price):
    return round(price * 0.5)


def show_menu():
    print("=== Northwind Lunch ===")
    for item in prices:
        print(f"{item}: {prices[item]} dollars")
