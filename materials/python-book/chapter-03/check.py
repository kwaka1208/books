"""第3回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {}
WORDS = {1: "Zm9yaw==", 2: "bmFwa2lu", 3: "bGFkbGU="}
THANKS = {
    1: "Haruka: 1番目が menu[0] なのは、慣れるまで変な感じがするよね。",
    2: "Haruka: 番号つきで読みやすい。この形、そのまま食堂に貼れそう。",
    3: "Haruka: 売り切れても、ちゃんと詰めて表示されるんだね。",
}
MENU = ["curry", "ramen", "salad", "soup", "sandwich"]
OTHER = ["udon", "pizza", "tea", "rice", "cake"]


def board(menu, new_item):
    return ([f"=== Menu ({len(menu)} items) ==="] + [f"{n}. {item}" for n, item in enumerate(menu, 1)]
            + [f"Added: {new_item}", f"Now {len(menu) + 1} items. Last: {new_item}"])


def judge(stage, path):
    lines = c.run(path)
    if stage == 1:
        return (c.compare(["No.1: curry", "No.3: salad"], lines)
                or c.follows(path, ["No.1: udon", "No.3: tea"], menu=OTHER))
    if stage == 2:
        return (c.compare(board(MENU, "udon"), lines)
                or c.follows(path, board(OTHER, "pasta"), menu=OTHER, new_item="pasta"))
    return c.compare(["Last: sandwich", "Sold out: ramen", "Now 4 items", "No.2: salad"], lines)


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第3回のチェック", check, (1, 2, 3))
