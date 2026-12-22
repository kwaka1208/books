"""第7回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）

チェックは、決めた入力（注文）を自動で流し込んで、何回か動かします。
"""
import ast
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {2}
FILES = {}
WORDS = {1: "cXVldWU=", 2: "cnVzaA==", 3: "c3RlYW0="}
THANKS = {
    1: "Yui: 5行が2行になった！ メニューが20品になっても、このままでいいんだね。",
    2: "Yui: 何品頼まれても大丈夫。これでお昼のピークを乗り切れるよ。",
    3: "Yui: カレーが一番人気なのは知ってたけど、数で見ると説得力があるね。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def session(items):
    lines = ["=== Northwind Lunch ==="] + [f"{item}: {price} dollars" for item, price in PRICES.items()]
    total = 0
    for item in items:
        lines.append(f"Order (or done): {item}")
        if item in PRICES:
            lines.append(f"{item}: {PRICES[item]} dollars")
            total = total + PRICES[item]
        else:
            lines.append(f"Sorry, no {item} today.")
    return lines + ["Order (or done): done", f"Total: {total} dollars"]


def tickets(orders):
    lines = [f"No.{number} {item} {PRICES[item]} dollars" for number, item in enumerate(orders, 1)]
    return lines + [f"Orders: {len(orders)}", f"Sales: {sum(PRICES[item] for item in orders)} dollars",
                    f"curry: {orders.count('curry')}"]


def need_loop(path, kind, word):
    if not c.has(path, kind):
        return f"{word} を使って書きましょう。同じような行を、1行ずつ並べて書いていませんか？"
    return ""


def judge(stage, path):
    if stage == 1:
        lines = c.run(path)
        return (need_loop(path, ast.For, "for")
                or c.compare([f"- {item}" for item in ["curry", "ramen", "salad", "soup", "sandwich"]], lines)
                or c.follows(path, ["- tea", "- coffee", "- juice"], menu=["tea", "coffee", "juice"]))
    if stage == 2:
        problem = need_loop(path, ast.While, "while")
        for items in (["curry", "salad"], ["soup", "pizza", "ramen", "ramen"], []):
            if problem:
                return problem
            problem = c.compare(session(items), c.run(path, items + ["done"]))
            if problem:
                problem = f"{c.spell(items + ['done'])} と入力したとき：" + problem
        return problem
    other = ["salad", "curry", "sandwich", "salad"]
    return (need_loop(path, ast.For, "for")
            or c.compare(tickets(["curry", "ramen", "curry", "soup", "curry"]), c.run(path))
            or c.follows(path, tickets(other), orders=other))


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第7回のチェック", check, (1, 2, 3))
