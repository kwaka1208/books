"""第12回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）

チェックは、決めた入力を自動で流し込んで、何回か動かします。
"""
import ast
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {1, 2}
FILES = {}
WORDS = {1: "aGVsbWV0", 2: "bmV0", 3: "bG9jaw=="}
THANKS = {
    1: "Kaito: two って打っても、もう止まらない。……じゃあ次は、もっと意地悪してみようかな。",
    2: "Kaito: 何を打っても止まらない。壊しに来た僕の負けだね。",
    3: "Kaito: 僕が壊しても、テストがすぐに見つけた。これで安心して直せるね。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
# Kaito が壊した関数。テストは、どれも見つけられなければならない
MUTANTS = [
    ("points", "def points(price):\n    return price // 2", "points を『値段 // 2』に"),
    ("total", "def total(order):\n    result = 0\n    for item in order:\n        result = result + prices[item]\n"
              "        return result\n    return result", "total を『1品目だけ足して返す』ように"),
    ("total", "def total(order):\n    result = 1\n    for item in order:\n        result = result + prices[item]\n"
              "    return result", "total を『1 から数え始める』ように"),
    ("total_points", "def total_points(order):\n    result = 0\n    for item in order:\n"
                     "        result = result + prices[item] // 2\n    return result",
     "total_points を『値段 // 2 で足す』ように"),
]


def bill(item, count):
    return [f"Total: {PRICES[item] * count} dollars", f"Points: {round(PRICES[item] * 0.5) * count}"]


def cases(path, runs):
    for inputs, expected in runs:
        problem = c.compare(expected, c.run(path, inputs))
        if problem:
            return f"{c.spell(inputs)} と入力したとき：" + problem
    return ""


def judge(stage, path):
    if stage == 1:
        return cases(path, [
            (["curry", "two"], ["Order: curry", "How many: two", "Please type a number."]),
            (["soup", "2.5"], ["Order: soup", "How many: 2.5", "Please type a number."]),
            (["curry", "2"], ["Order: curry", "How many: 2"] + bill("curry", 2)),
        ])
    if stage == 2:
        sorry = "Sorry, no {} today."
        return cases(path, [
            (["pizza", "Curry", "curry", "two", "0", "2"],
             ["Order: pizza", sorry.format("pizza"), "Order: Curry", sorry.format("Curry"), "Order: curry",
              "How many: two", "Please type a number.", "How many: 0", "Please type 1 or more.", "How many: 2"]
             + bill("curry", 2)),
            (["salad", "-1", "", "3"],
             ["Order: salad", "How many: -1",
              "Please type 1 or more.", "How many:", "Please type a number.", "How many: 3"] + bill("salad", 3)),
            (["sandwich", "1"], ["Order: sandwich", "How many: 1"] + bill("sandwich", 1)),
        ])
    try:
        lines = c.run(path)
    except c.Stop as stop:
        if "AssertionError" in str(stop):
            raise c.Stop(f"{stop}\n\nテストが通りませんでした。上の関数は直さずに、そのテストの「正しい値」を、"
                         "紙の上でもう一度計算してみましょう。値段は、メニューの値段（7、8、4、3、6 ドル）を使います。")
        raise
    asserts = [node for node in ast.walk(c.tree(path)) if isinstance(node, ast.Assert)]
    if len(asserts) < 4:
        return f"assert が{len(asserts)}個しかありません。全部で4つ以上書きましょう。"
    for name in ("points", "total", "total_points"):
        if not any(isinstance(n, ast.Call) and getattr(n.func, "id", None) == name
                   for node in asserts for n in ast.walk(node)):
            return f"関数 {name} を確かめる assert がありません。3つの関数それぞれに、少なくとも1つ書きましょう。"
    problem = c.compare(["All tests passed."], lines)
    if problem:
        return "テストがすべて通ったら、最後に All tests passed. と表示しましょう。\n" + problem
    for name, code, how in MUTANTS:
        if not c.broken(path, name, code):
            return (f"Kaito が {how}壊しても、テストが全部通ってしまいました。\n"
                    "この壊れ方を見つけられるテストを足しましょう。")
    return ""


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第12回のチェック", check, (1, 2, 3))
