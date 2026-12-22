"""第13回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
import csv
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {}
WORDS = {1: "Y2hhcnQ=", 2: "cmliYm9u", 3: "Y3JheW9u"}
THANKS = {
    1: "Haruka: 数えるのも、コンピューターに任せればあっという間だね。",
    2: "Haruka: カレーが一番なのは予想どおり。でもスープがこんなに出てるのは意外！",
    3: "Haruka: グラフにすると、ひと目でわかる。これ、そのまま資料に使わせてね。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
OTHER_WEEK = [["Mon", "Ren", "ramen", "8"], ["Mon", "Yu", "soup", "3"], ["Tue", "Ren", "ramen", "8"],
              ["Wed", "Aki", "salad", "4"]]
NO_MATPLOTLIB = ("グラフの道具 matplotlib が入っていません。\n"
                 "ターミナルの人は、python3 -m pip install matplotlib で入れてから、もう一度試しましょう。\n"
                 "（Colab には、はじめから入っています）")


def counting(orders):
    return [f"{item}: {orders.count(item)}" for item in PRICES]


def report(rows):
    items = [row[2] for row in rows]
    lines = ["=== Weekly report ==="]
    for item in PRICES:
        lines.append(f"{item}: {items.count(item)} orders, {items.count(item) * PRICES[item]} dollars")
    best = max(PRICES, key=items.count)
    return lines + [f"Total: {len(items)} orders, {sum(PRICES[item] for item in items)} dollars", f"Best: {best}"]


def week_rows(path):
    with open(path, encoding="utf-8", newline="") as file:
        return [row for row in csv.reader(file) if row][1:]


def with_other_week(path, run):
    """week.csv を別の週の記録に一時的に書き換えて run() を動かし、終わったら元に戻す。"""
    data = path.parent / "week.csv"
    original = data.read_text(encoding="utf-8")
    try:
        data.write_text("day,customer,item,price\n" + "".join(",".join(row) + "\n" for row in OTHER_WEEK),
                        encoding="utf-8")
        return run()
    finally:
        data.write_text(original, encoding="utf-8")


def judge(stage, path):
    if stage == 1:
        other = ["salad", "salad", "sandwich"]
        return (c.compare(counting(["curry", "soup", "curry", "ramen", "soup", "curry"]), c.run(path))
                or c.follows(path, counting(other), orders=other))
    data = path.parent / "week.csv"
    if not data.exists():
        return f"week.csv が見つかりません。配られた week.csv を、{path.name} と同じフォルダに置きましょう。"
    if stage == 2:
        problem = c.compare(report(week_rows(data)), c.run(path))
        if problem:
            return problem
        problem = with_other_week(path, lambda: c.compare(report(OTHER_WEEK), c.run(path, quiet=True)))
        if problem:
            return "week.csv を別の週の記録に変えて動かすと、表示が合いません。数を直接書いていませんか？\n" + problem
        return ""
    image = path.parent / "report.png"
    if image.exists():
        image.unlink()
    try:
        lines = c.run(path)
    except c.Stop as stop:
        if "No module named 'matplotlib'" in str(stop):
            raise c.Stop(NO_MATPLOTLIB)
        raise
    if c.calls(path, "bar") < 1:
        return "棒グラフは plt.bar で描きましょう。"
    if not image.exists():
        return "report.png ができていません。plt.savefig(\"report.png\") で保存しましょう。"
    if not image.read_bytes().startswith(b"\x89PNG"):
        return "report.png が、PNG の画像になっていません。"
    return c.compare(["Saved: report.png"], lines)


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第13回のチェック", check, (1, 2, 3))
