"""第1回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()   # input を使うステージ（Colab では、先にセルの中で動かす）
FILES = {}            # stageN.py 以外のファイルに書くステージ
LINE = "-" * 24
MENU = ["=== Northwind Lunch ===", "Today: curry", "Price: 7 dollars", "Open: 11:30"]
WORDS = {1: "c3Bvb24=", 2: "dHJheQ==", 3: "YXByb24="}
THANKS = {
    1: "Misaki: うん、動いてるね。これで準備はばっちり。",
    2: "Misaki: 助かった！ これで今日のメニューが出せる。\n"
       "        次は、このメニュー板を自分の手で作り直してもらうよ。",
    3: "Misaki: いい名札だね。今日からそれを付けてね。",
}


def check_badge(lines):
    if len(lines) != 5:
        return f"名札は5行です。今は{len(lines)}行あります。"
    for number in (1, 5):
        got = lines[number - 1]
        if got != LINE:
            if set(got) == {"-"}:
                return f"{number}行目の - は24個です。今は{len(got)}個あります。"
            return f"{number}行目は、半角の - だけを24個並べます。"
    if lines[1].strip() != "INTERN":
        return "2行目に INTERN と表示してください。"
    for number, label in ((3, "Name:"), (4, "Team:")):
        text = lines[number - 1].strip()
        if not text.startswith(label):
            return f"{number}行目は {label} で始めてください。"
        if not text[len(label):].strip():
            return f"{number}行目の {label} のあとが空です。"
    return ""


def judge(stage, path):
    lines = c.run(path)
    if stage == 1:
        return c.compare(["Good morning, Northwind!"], lines)
    if stage == 2:
        return c.compare(MENU, lines)
    return check_badge(lines)


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第1回のチェック", check, (1, 2, 3))
