import lunch


# この関数を lunch.py に移して、ここからは消しましょう
def show_receipt(name, order):
    print(f"--- Receipt: {name} ---")
    for item in order:
        print(f"{item} {lunch.prices[item]}")
    print(f"Total: {lunch.total(order)} dollars")
    print(f"Points: {lunch.total_points(order)}")


show_receipt("Taro", ["curry", "soup", "curry"])
show_receipt("Aki", ["salad"])
