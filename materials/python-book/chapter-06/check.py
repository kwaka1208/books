"""第6回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）

チェックは、決めた入力（注文と数など）を自動で流し込んで、何回か動かします。
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {2, 3}
FILES = {}
WORDS = {1: "Y29pbg==", 2: "cmVjZWlwdA==", 3: "d2FsbGV0"}
THANKS = {
    1: "Yui: 数と文字は、そのままではつなげられないんだね。",
    2: "Yui: これで、レジの計算を人がしなくてよくなる。ポイントもちゃんと付いてるね。",
    3: "Yui: おつりまで出せたら、もう立派なレジだよ。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def bill(item, count, paid=None):
    """注文1件の、画面に出るはずの行。ポイントは1品ごとに round(値段 * 0.5)。"""
    price = PRICES[item]
    total = price * count
    lines = [f"Order: {item}", f"How many: {count}", f"Total: {total} dollars",
             f"Points: {round(price * 0.5) * count}"]
    if paid is None:
        return lines
    lines.append(f"Paid: {paid}")
    if paid < total:
        return lines + [f"Not enough. {total - paid} dollars short."]
    return lines + [f"Change: {paid - total} dollars"]


def judge(stage, path):
    if stage == 1:
        return (c.compare(["Total: 21 dollars"], c.run(path))
                or c.follows(path, ["Total: 16 dollars"], price=8, count=2))
    cases = [("curry", 2), ("salad", 3), ("soup", 1)] if stage == 2 else [
        ("ramen", 1, 10), ("curry", 2, 10), ("soup", 2, 6)]
    for case in cases:
        inputs = [str(value) for value in case]
        problem = c.compare(bill(*case), c.run(path, inputs))
        if problem:
            return f"{', '.join(inputs)} と入力したとき：" + problem
    return ""


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第6回のチェック", check, (1, 2, 3))
