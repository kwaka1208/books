"""第14回のチェック。合格すると合言葉が表示されます。

  python3 check.py --stage 1     （Windows は python check.py --stage 1）
"""
import ast
from pathlib import Path

import checklib as c

HERE = Path(__file__).resolve().parent
INTERACTIVE = set()
FILES = {3: "README.md"}
WORDS = {1: "cGFyY2Vs", 2: "YnJpZGdl", 3: "Y29tcGFzcw=="}
THANKS = {
    1: "Misaki: import すれば、別のファイルの部品がそのまま使える。道具箱みたいでしょ。",
    2: "Misaki: 部品は lunch.py、動かす手順は stage2.py。分けておくと、次の人が迷わない。",
    3: "Misaki: README があれば、このプログラムを初めて見た人も動かせる。引き継ぎの準備、完了だね。",
}
PRICES = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}
SECTIONS = ["## 使い方", "## ファイル", "## 作った人"]


def menu():
    return ["=== Northwind Lunch ==="] + [f"{item}: {price} dollars" for item, price in PRICES.items()]


def receipt(name, order):
    return ([f"--- Receipt: {name} ---"] + [f"{item} {PRICES[item]}" for item in order]
            + [f"Total: {sum(PRICES[item] for item in order)} dollars",
               f"Points: {sum(round(PRICES[item] * 0.5) for item in order)}"])


def imports_lunch(path):
    return any(isinstance(node, ast.Import) and any(alias.name == "lunch" for alias in node.names)
               or isinstance(node, ast.ImportFrom) and node.module == "lunch"
               for node in ast.walk(c.tree(path)))


def own_parts(path):
    """stage のファイルに、自分で関数や値段の辞書を書いていないか。"""
    if c.functions(path):
        return f"{path.name} の中に def があります。関数は lunch.py に置いて、import して使いましょう。"
    for node in c.tree(path).body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
            return f"{path.name} の中に辞書があります。値段は lunch.py の prices を使いましょう。"
    return ""


def sections(text):
    """README を見出しごとに分ける。"""
    found, current = {}, None
    for line in text.splitlines():
        if line.startswith("#"):
            current = line.strip()
            found[current] = []
        elif current and line.strip():
            found[current].append(line.strip())
    return found


def judge(stage, path):
    module = path.parent / "lunch.py"
    if stage in (1, 2) and not module.exists():
        return f"lunch.py が見つかりません。配られた lunch.py を、{path.name} と同じフォルダに置きましょう。"
    if stage == 1:
        lines = c.run(path)
        if not imports_lunch(path):
            return "import lunch を書いて、lunch.py の部品を借りましょう。"
        return own_parts(path) or c.compare(menu() + ["curry: 4 points", "soup: 2 points"], lines)
    if stage == 2:
        lines = c.run(path)
        if not imports_lunch(path):
            return "import lunch を書いて、lunch.py の部品を借りましょう。"
        problem = own_parts(path)
        if problem:
            return problem
        c.need_functions(module, "show_receipt")
        alone = c.call(module, 'show_receipt("Mio", ["ramen", "sandwich"])')[:-1]
        return (c.compare(receipt("Mio", ["ramen", "sandwich"]), alone)
                or c.compare(receipt("Taro", ["curry", "soup", "curry"]) + receipt("Aki", ["salad"]), lines))
    text = path.read_text(encoding="utf-8")
    found = sections(text)
    titles = [line for line in text.splitlines() if line.startswith("# ")]
    if not titles:
        return "1行目に、# から始まる題（例: # Northwind Lunch）を書きましょう。"
    if any("（ここに" in line for line in text.splitlines()):
        return "「（ここに…）」の行を、自分の説明に書きかえましょう。"
    for heading in SECTIONS:
        if heading not in found:
            return f"見出し「{heading}」がありません。"
        if not found[heading]:
            return f"見出し「{heading}」の下が空です。"
    if not any("python" in line for line in found["## 使い方"]):
        return "「## 使い方」に、動かすコマンド（例: python3 stage2.py）を書きましょう。"
    if not any("lunch.py" in line for line in found["## ファイル"]):
        return "「## ファイル」に、lunch.py が何のファイルかを書きましょう。"
    print("README.md を確かめました。")
    return ""


def check(stage, path=None):
    return c.check(stage, path or HERE / FILES.get(stage, f"stage{stage}.py"), judge, WORDS, THANKS)


if __name__ == "__main__":
    c.main("第14回のチェック", check, (1, 2, 3))
