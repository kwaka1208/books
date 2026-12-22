"""第8回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）

チェックは、決めた入力（名前・注文・数）を自動で流し込んで、何回か動かします。
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {2, 3}
FILES = {}
WORDS = {1: "c2lnbg==", 2: "c2h1dHRlcg==", 3: "bGFudGVybg=="}
THANKS = {
    1: "Haruto: 開店の表示、いいね。ここから1日が始まる。",
    2: "Yui: 名前を呼んで、合計とポイントまで。窓口の仕事が全部入ってる！",
    3: "Misaki: 開店から閉店まで、1本のプログラムで動いた。これが、Northwind Lunch の最初の形だよ。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
OTHER = {"curry": 9, "tea": 2}


def opening(prices=PRICES, open_time="11:30"):
    return (["=== Northwind Lunch ==="] + [f"{item}: {price} dollars" for item, price in prices.items()]
            + [f"Open: {open_time}"])


def customer(name, orders, prompt="Name: "):
    """1人分の行と、その人の合計。orders は (品名, 数) の並び。数が None ならメニューにない品。"""
    lines = [f"{prompt}{name}"]
    total = points = 0
    for item, count in orders:
        lines.append(f"Order (or done): {item}")
        if item in PRICES:
            lines += [f"How many: {count}", f"{item} x {count}: {PRICES[item] * count} dollars"]
            total = total + PRICES[item] * count
            points = points + round(PRICES[item] * 0.5) * count
        else:
            lines.append(f"Sorry, no {item} today.")
    lines += ["Order (or done): done", f"{name}, your total is {total} dollars.", f"Points: {points}", "Thank you!"]
    return lines, total


def typed(name, orders):
    answers = [name]
    for item, count in orders:
        answers += [item] if item not in PRICES else [item, str(count)]
    return answers + ["done"]


ONE = [("Taro", [("curry", 2), ("pizza", None), ("soup", 1)]), ("Aki", [("sandwich", 3)]), ("Mio", [])]


def judge(stage, path):
    if stage == 1:
        return (c.compare(opening(), c.run(path))
                or c.follows(path, opening(OTHER, "12:00"), prices=OTHER, open_time="12:00"))
    if stage == 2:
        for name, orders in ONE:
            lines, total = customer(name, orders)
            inputs = typed(name, orders)
            problem = c.compare(opening() + lines, c.run(path, inputs))
            if problem:
                return f"{c.spell(inputs)} と入力したとき：" + problem
        return ""
    days = [ONE[:2], [], [ONE[1], ONE[1], ONE[2]]]
    for day in days:
        expected, inputs, sales = opening(), [], 0
        for name, orders in day:
            lines, total = customer(name, orders, "Customer (or close): ")
            expected += lines
            inputs += typed(name, orders)
            sales = sales + total
        expected += ["Customer (or close): close", "=== Closed ===", f"Customers: {len(day)}", f"Sales: {sales} dollars"]
        problem = c.compare(expected, c.run(path, inputs + ["close"]))
        if problem:
            return f"{c.spell(inputs + ['close'])} と入力したとき：" + problem
    return ""


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第8回のチェック", check, (1, 2, 3))
