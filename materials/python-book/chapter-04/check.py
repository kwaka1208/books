"""第4回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {}
WORDS = {1: "c2FsdA==", 2: "cGVwcGVy", 3: "bXVn"}
THANKS = {
    1: "Haruka: 名前で値段が引けるの、辞書みたいで便利だね。",
    2: "Haruka: 値段が変わっても、上の1行を直せばいいんだ。助かる。",
    3: "Haruka: 大文字と小文字で別物なんだね。資料に書いておこう。",
}
MENU = ["curry", "ramen", "salad", "soup", "sandwich"]
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
OTHER = {"curry": 9, "ramen": 11, "salad": 2, "soup": 4, "sandwich": 10}


def table(prices, new_item, new_price):
    return (["=== Price list ==="] + [f"{item}: {prices[item]} dollars" for item in MENU]
            + [f"Added: {new_item} ({new_price} dollars)", f"Now {len(prices) + 1} items"])


def judge(stage, path):
    lines = c.run(path)
    if stage == 1:
        return (c.compare(["curry: 7 dollars", "soup: 3 dollars"], lines)
                or c.follows(path, ["curry: 9 dollars", "soup: 4 dollars"], prices=OTHER))
    if stage == 2:
        return (c.compare(table(PRICES, "udon", 6), lines)
                or c.follows(path, table(OTHER, "pasta", 12), prices=OTHER, new_item="pasta", new_price=12))
    return c.compare(["curry: 7 dollars", "soup: 3 -> 4 dollars", "Items: 5"], lines)


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第4回のチェック", check, (1, 2, 3))
