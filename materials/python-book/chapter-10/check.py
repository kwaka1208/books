"""第10回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
import ast
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {}
WORDS = {1: "d2hpc2s=", 2: "c2NhbGU=", 3: "c3BpY2U="}
THANKS = {
    1: "Haruto: 計算を関数にしておけば、ルールが変わっても直すのは1か所だね。",
    2: "Haruto: 関数が関数を使ってる。小さな部品を組み合わせるのが、いい設計だよ。",
    3: "Haruto: 引数を変えるだけで、誰のレシートでも出せる。これはもう立派な部品だ。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def points(price):
    return round(price * 0.5)


def receipt(name, order):
    return ([f"--- Receipt: {name} ---"] + [f"{item} {PRICES[item]}" for item in order]
            + [f"Total: {sum(PRICES[item] for item in order)} dollars",
               f"Points: {sum(points(PRICES[item]) for item in order)}"])


def returns(path, cases):
    """関数が、決めた引数で決めた値を返すか。cases は {呼び出し: 正しい戻り値}。"""
    got = c.call(path, *cases)
    for (call, want), result in zip(cases.items(), got[-len(cases):]):
        if result != repr(want):
            if result == "None":
                return f"{call} が何も返していません。print ではなく return で返しましょう。"
            return f"{call} の戻り値が違います。\n  正しい値: {want!r}\n  返した値: {result}"
    return ""


def uses(path, function, name):
    """関数 function の中で、関数 name を呼んでいるか。"""
    node = c.functions(path)[function]
    return any(isinstance(n, ast.Call) and getattr(n.func, "id", None) == name for n in ast.walk(node))


def judge(stage, path):
    if stage == 1:
        lines = c.run(path)
        c.need_functions(path, "points")
        return (returns(path, {"points(7)": 4, "points(8)": 4, "points(3)": 2, "points(6)": 3, "points(10)": 5})
                or c.compare([f"{item}: {points(price)} points" for item, price in PRICES.items()], lines))
    if stage == 2:
        lines = c.run(path)
        c.need_functions(path, "points", "total", "total_points")
        if not uses(path, "total_points", "points"):
            return "total_points の中で、関数 points を使いましょう。ポイントの計算を、もう一度書かずに済みます。"
        return (returns(path, {'total(["curry", "soup"])': 10, "total([])": 0, 'total(["ramen", "ramen", "salad"])': 20,
                               'total_points(["curry", "soup"])': 6, 'total_points(["sandwich", "curry"])': 7,
                               "total_points([])": 0})
                or c.compare(["Total: 17 dollars", "Points: 10"], lines))
    lines = c.run(path)
    c.need_functions(path, "points", "total", "total_points", "show_receipt")
    if not (uses(path, "show_receipt", "total") and uses(path, "show_receipt", "total_points")):
        return "show_receipt の中で、関数 total と total_points を使いましょう。"
    alone = c.call(path, 'show_receipt("Mio", ["ramen", "sandwich"])')[:-1]
    return (c.compare(receipt("Mio", ["ramen", "sandwich"]), alone)
            or c.compare(receipt("Taro", ["curry", "soup", "curry"]) + receipt("Aki", ["salad"]), lines))


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第10回のチェック", check, (1, 2, 3))
