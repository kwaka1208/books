"""第9回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
import ast
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = {3}
FILES = {}
WORDS = {1: "cmVjaXBl", 2: "bGFiZWw=", 3: "a2V0dGxl"}
THANKS = {
    1: "Haruto: 名前が付くと、何をしている行なのかが読める。それが関数のいちばんの良さだよ。",
    2: "Haruto: 3か所にあったものが1か所になった。直すときも1か所で済む。いいレビューになったね。",
    3: "Haruto: 使う人が迷ったときの help、気が利いてる。関数から関数も呼べるんだ。",
}
LINE = "-" * 24
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
HELP = "Commands: menu, help, done"


def menu(prices):
    return ["=== Northwind Lunch ==="] + [f"{item}: {price} dollars" for item, price in prices.items()]


def session(items):
    lines, total = menu(PRICES), 0
    for item in items:
        lines.append(f"Order (or done): {item}")
        if item == "menu":
            lines += menu(PRICES)
        elif item == "help":
            lines.append(HELP)
        elif item in PRICES:
            lines.append(f"{item}: {PRICES[item]} dollars")
            total = total + PRICES[item]
        else:
            lines.append(f"Sorry, no {item} today.")
    return lines + ["Order (or done): done", f"Total: {total} dollars"]


def printed(path, call, expected):
    """関数を1回だけ呼んだときに、expected の行だけを表示するか。"""
    lines = c.call(path, call)[:-1]   # 最後の行は、戻り値（None）
    problem = c.compare(expected, lines)
    return f"{call} を1回だけ呼んだとき：" + problem if problem else ""


def judge(stage, path):
    if stage == 1:
        lines = c.run(path)
        c.need_functions(path, "show_line")
        if c.calls(path, "show_line") < 2:
            return "show_line() を2回呼んで、上と下に線を引きましょう。"
        return (printed(path, "show_line()", [LINE])
                or c.compare([LINE, "Northwind Lunch", LINE], lines))
    if stage == 2:
        lines = c.run(path)
        c.need_functions(path, "show_menu")
        if c.outside_functions(path, ast.For):
            return "関数の外に、まだ for が残っています。値段表を出す部分は、show_menu() の呼び出しに置きかえましょう。"
        changed = dict(PRICES, soup=4)
        return (printed(path, "show_menu()", menu(PRICES))
                or c.compare(menu(PRICES) + ["Open: 11:30"] + menu(changed) + ["Changed: soup"]
                             + menu(dict(changed, udon=6)) + ["New: udon"], lines))
    c.need_functions(path, "show_menu", "show_help")
    problem = printed(path, "show_help()", [HELP])
    for items in (["help", "curry", "menu", "salad"], ["pizza", "menu"], []):
        if problem:
            return problem
        problem = c.compare(session(items), c.run(path, items + ["done"]))
        if problem:
            problem = f"{c.spell(items + ['done'])} と入力したとき：" + problem
    return problem


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第9回のチェック", check, (1, 2, 3))
