"""第5回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）

チェックは、決めた入力（名前や注文）を自動で流し込んで、何回か動かします。
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {1, 2, 3}
FILES = {}
WORDS = {1: "YmVsbA==", 2: "dGlja2V0", 3: "Y291bnRlcg=="}
THANKS = {
    1: "Yui: 名前を呼んでもらえると、ちょっとうれしいよね。",
    2: "Yui: メニューにないものを頼まれても、ちゃんと答えられる。これなら窓口に出せるよ。",
    3: "Yui: 段がそろうと、どこまでが if の中か、ひと目でわかるね。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}


def order(item, water=False):
    lines = [f"Order: {item}".rstrip()]
    if item == "":
        lines.append("Please type a menu item.")
    elif water and item == "water":
        lines.append("Water is free.")
    elif item in PRICES:
        lines += [f"{item}: {PRICES[item]} dollars", "Thank you!"]
    else:
        lines.append(f"Sorry, no {item} today.")
    return lines + ["Next, please."]


def cases(path, items, water=False):
    for item in items:
        lines = c.run(path, [item])
        problem = c.compare(order(item, water), lines)
        if problem:
            return f"{c.typed(item)}：" + problem
    return ""


def judge(stage, path):
    if stage == 1:
        for name in ("Taro", "Aki"):
            problem = c.compare([f"Name: {name}", f"Hello, {name}!"], c.run(path, [name]))
            if problem:
                return f"{c.typed(name)}：" + problem
        return ""
    if stage == 2:
        return cases(path, ["curry", "soup", "pizza"])
    return cases(path, ["salad", "", "water", "Curry"], water=True)


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第5回のチェック", check, (1, 2, 3))
