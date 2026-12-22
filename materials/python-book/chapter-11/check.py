"""第11回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
import csv
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {}
WORDS = {1: "bGVkZ2Vy", 2: "Zm9sZGVy", 3: "cGVuY2ls"}
THANKS = {
    1: "Daiki: プログラムが終わっても、記録はファイルに残る。運用の基本だね。",
    2: "Daiki: CSV なら、表計算ソフトでもそのまま開ける。これで毎日の注文が残せるよ。",
    3: "Daiki: 残した記録から、数字が出てきた。記録は、読み返して初めて役に立つんだ。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
OTHER_DAY = [["Ren", "ramen", "8"], ["Ren", "ramen", "8"], ["Yu", "soup", "3"]]


def fresh(path, name):
    """プログラムが作るはずのファイルを、動かす前に消しておく。"""
    target = path.parent / name
    if target.exists():
        target.unlink()
    return target


def written(target):
    if not target.exists():
        raise c.Stop(f"{target.name} ができていません。ファイルの名前と、open の \"w\" を確かめましょう。")
    return target.read_text(encoding="utf-8")


def csv_rows(target):
    with open(target, encoding="utf-8", newline="") as file:
        return [row for row in csv.reader(file) if row]


def same_csv(target, orders):
    """target の CSV が、orders の注文を正しく書き出したものか。"""
    want = [["customer", "item", "price"]] + [[name, item, str(PRICES[item])] for name, item in orders]
    got = csv_rows(target) if target.exists() else written(target)
    for number, expected in enumerate(want, 1):
        actual = got[number - 1] if number <= len(got) else []
        if expected != actual:
            return (f"orders.csv の{number}行目が違います。\n  期待した行: {','.join(expected)}\n"
                    f"  実際の行  : {','.join(actual) or '（ありません）'}")
    if len(got) > len(want):
        return f"orders.csv の行が多すぎます。見出しと注文の{len(want)}行だけにしましょう。"
    return ""


def summary(rows):
    return [f"Orders: {len(rows)}", f"Sales: {sum(int(row[2]) for row in rows)} dollars",
            f"Points: {sum(round(int(row[2]) * 0.5) for row in rows)}"]


def judge(stage, path):
    if stage == 1:
        target = fresh(path, "log.txt")
        lines = c.run(path)
        text = written(target)
        want = "Open: 11:30\nClose: 14:00\n"
        if text.rstrip("\n") != want.rstrip("\n"):
            return "log.txt の中身が違います。\n" + c.compare(want.splitlines(), text.splitlines())
        problem = c.compare(want.splitlines(), lines)
        if problem:
            return "log.txt を読み直して表示したところ：" + problem
        problem = c.follows(path, ["Open: 12:00", "Close: 15:30"], open_time="12:00", close_time="15:30")
        c.run(path, quiet=True)  # 書き換えた値で作った log.txt を、元に戻す
        return problem
    if stage == 2:
        target = fresh(path, "orders.csv")
        lines = c.run(path)
        orders = [["Taro", "curry"], ["Aki", "soup"], ["Taro", "salad"], ["Mio", "ramen"]]
        problem = same_csv(target, orders) or c.compare([f"Saved {len(orders)} orders."], lines)
        if problem:
            return problem
        other = [["Ren", "sandwich"], ["Yu", "soup"]]
        problem = c.follows(path, [f"Saved {len(other)} orders."], orders=other) or same_csv(target, other)
        c.run(path, quiet=True)  # 書き換えた値で作った orders.csv を、元に戻す
        if problem:
            return "orders を別の注文に変えて動かしたところ：" + problem
        return ""
    data = path.parent / "day1.csv"
    if not data.exists():
        return "day1.csv が見つかりません。配られた day1.csv を、stage3.py と同じフォルダに置きましょう。"
    original = data.read_text(encoding="utf-8")
    problem = c.compare(summary(csv_rows(data)[1:]), c.run(path))
    if problem:
        return problem
    try:
        data.write_text("customer,item,price\n" + "".join(",".join(row) + "\n" for row in OTHER_DAY), encoding="utf-8")
        problem = c.compare(summary(OTHER_DAY), c.run(path, quiet=True))
    finally:
        data.write_text(original, encoding="utf-8")
    if problem:
        return "day1.csv を別の日の記録に変えて動かすと、表示が合いません。数を直接書いていませんか？\n" + problem
    return ""


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第11回のチェック", check, (1, 2, 3))
