"""第2回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {}
WORDS = {1: "cGxhdGU=", 2: "Y2hhbGs=", 3: "bGFueWFyZA=="}
THANKS = {
    1: "Misaki: そう、変数に入れておけば、あとから中身を変えられるんだ。",
    2: "Misaki: いいね。これで明日のメニューが変わっても、上の3行を直すだけだ。",
    3: "Misaki: 幅も名前も変えられる名札か。Haruka が喜びそう。",
}


def board(today, price, open_time):
    return ["=== Northwind Lunch ===", f"Today: {today}", f"Price: {price} dollars", f"Open: {open_time}"]


def badge(nickname, team, width):
    return ["-" * width, " INTERN", f" Name: {nickname}", f" Team: {team}", "-" * width]


def judge(stage, path):
    lines = c.run(path)
    if stage == 1:
        return (c.compare(["=== Northwind Lunch ===", "Today: curry"], lines)
                or c.follows(path, ["=== Northwind Lunch ===", "Today: soup"], today="soup")
                or c.follows(path, ["=== Lunch ===", "Today: curry"], shop="Lunch"))
    if stage == 2:
        return (c.compare(board("ramen", 8, "11:30"), lines)
                or c.follows(path, board("salad", 4, "12:00"), today="salad", price=4, open_time="12:00"))
    return (c.follows(path, badge("Aki", "Northwind Lunch", 24), nickname="Aki", team="Northwind Lunch", width=24)
            or c.follows(path, badge("Mio", "Lunch App", 30), nickname="Mio", team="Lunch App", width=30))


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第2回のチェック", check, (1, 2, 3))
