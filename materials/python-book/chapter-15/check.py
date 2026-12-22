"""第15回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）

チェックは、決めた入力（名前・注文・数）を自動で流し込んで、何回か動かします。
"""
import ast
import csv
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {1, 3}
FILES = {2: "presentation.md"}
WORDS = {1: "YmFkZ2U=", 2: "aGFyYm9y", 3: "c3VucmlzZQ=="}
THANKS = {
    1: "Misaki: 開店から閉店、記録まで。Northwind Lunch 1.0、完成だね。\n"
       "Haruto: 最初のレビューのときより、ずっと読みやすい。\n"
       "Yui: 窓口のみんなも、もうこれなしでは回らないって。\n"
       "Daiki: orders.csv、毎日ちゃんと残ってるよ。\n"
       "Kaito: 何を打っても止まらない。……たぶんね。また壊しに行くよ。\n"
       "Haruka: 来月のメニュー会議、このデータで決めるからね。",
    2: "Haruka: 発表、楽しみにしてる。うまく話そうとしなくていいよ。やったことを、そのまま。",
    3: "Misaki: 自分で考えた機能か。インターンが終わっても、続きが見たくなるね。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
SECTIONS = ["## 作ったもの", "## 工夫したところ", "## つまずいて直したこと", "## 次にやりたいこと"]
DAYS = [
    [("Taro", [("curry", 2), ("pizza", None), ("soup", 1)]), ("Aki", [("sandwich", 3)])],
    [],
    [("Mio", []), ("Ren", [("ramen", 1), ("salad", 2)])],
]


def day(customers):
    """1日分の、入力・画面に出るはずの行・orders.csv の行。"""
    inputs = []
    lines = ["=== Northwind Lunch ==="] + [f"{item}: {price} dollars" for item, price in PRICES.items()]
    rows = [["customer", "item", "count", "amount"]]
    sales = 0
    for name, orders in customers:
        inputs.append(name)
        lines.append(f"Customer (or close): {name}")
        total = points = 0
        for item, count in orders:
            lines.append(f"Order (or done): {item}")
            if item in PRICES:
                inputs += [item, str(count)]
                amount = PRICES[item] * count
                lines += [f"How many: {count}", f"{item} x {count}: {amount} dollars"]
                rows.append([name, item, str(count), str(amount)])
                total = total + amount
                points = points + round(PRICES[item] * 0.5) * count
            else:
                inputs.append(item)
                lines.append(f"Sorry, no {item} today.")
        inputs.append("done")
        lines += ["Order (or done): done", f"{name}, your total is {total} dollars.", f"Points: {points}",
                  "Thank you!"]
        sales = sales + total
    inputs.append("close")
    lines += ["Customer (or close): close", "=== Closed ===", f"Customers: {len(customers)}",
              f"Sales: {sales} dollars", "Saved: orders.csv"]
    return inputs, lines, rows


def saved(path, rows):
    target = path.parent / "orders.csv"
    if not target.exists():
        return "orders.csv ができていません。"
    with open(target, encoding="utf-8", newline="") as file:
        got = [row for row in csv.reader(file) if row]
    for number, expected in enumerate(rows, 1):
        actual = got[number - 1] if number <= len(got) else []
        if expected != actual:
            return (f"orders.csv の{number}行目が違います。\n  期待した行: {','.join(expected)}\n"
                    f"  実際の行  : {','.join(actual) or '（ありません）'}")
    if len(got) > len(rows):
        return f"orders.csv の行が多すぎます。見出しと注文の{len(rows)}行だけにしましょう。"
    return ""


def whole_days(path, check_lines):
    for customers in DAYS:
        inputs, expected, rows = day(customers)
        target = path.parent / "orders.csv"
        if target.exists():
            target.unlink()
        problem = check_lines(expected, c.run(path, inputs)) or saved(path, rows)
        if problem:
            return f"{c.spell(inputs)} と入力したとき：" + problem
    return ""


def sections(text):
    found, current = {}, None
    for line in text.splitlines():
        if line.startswith("#"):
            current = line.strip()
            found[current] = []
        elif current and line.strip():
            found[current].append(line.strip())
    return found


def judge(stage, path):
    module = path.parent / "lunch.py"
    if stage in (1, 3) and not module.exists():
        return f"lunch.py が見つかりません。配られた lunch.py を、{path.name} と同じフォルダに置きましょう。"
    if stage == 1:
        return whole_days(path, c.compare)
    if stage == 2:
        found = sections(path.read_text(encoding="utf-8"))
        for heading in SECTIONS:
            if heading not in found:
                return f"見出し「{heading}」がありません。"
            if not found[heading]:
                return f"見出し「{heading}」の下が空です。1行でもいいので、自分の言葉で書きましょう。"
        print("presentation.md を確かめました。")
        return ""
    base = path.parent / "stage1.py"
    if base.exists() and ast.dump(c.tree(base)) == ast.dump(c.tree(path)):
        return "stage1.py と同じプログラムです。自分で考えた機能を、1つ足しましょう。"
    problem = whole_days(path, c.in_order)
    if problem:
        return ("機能を足しても、今までの動きは変えないようにしましょう。\n" + problem)
    return ""


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第15回のチェック", check, (1, 2, 3))
