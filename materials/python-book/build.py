"""chapter-XX/ から、学生に配るファイルを dist/ に作る。

  python3 build.py

- chapter-XX.zip   : ターミナルの人向け（課題のファイル、check.py、checklib.py）
- chapter-XX.ipynb : Colab の人向け（1冊で完結。ほかのファイルは要らない）

回ごとの設定は chapter-XX/chapter.json に書く。
- title  : 回の題
- stages : ステージの番号と名前
- edit   : 学生が直すファイル（stageN.py 以外）と、それを置く場所（そのステージの前）。例: [["lunch.py", 1]]
- data   : 学生は直さないが、プログラムが読むファイル（CSV など）。Colab では準備のセルが書き出す
input を使うステージ（INTERACTIVE）と、stageN.py 以外に書くステージ（FILES）は、check.py に書く。
"""
import ast
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
LIBRARY = ROOT / "common" / "checklib.py"

MAGIC = '''
import importlib, sys
from pathlib import Path
from IPython import get_ipython
from IPython.core.magic import register_cell_magic
for name, text in FILES.items():
    Path(name).write_text(text, encoding="utf-8")
if str(Path.cwd()) not in sys.path:
    sys.path.insert(0, str(Path.cwd()))
importlib.invalidate_caches()
import checklib, check
importlib.reload(checklib)
importlib.reload(check)


def forget_own_modules():
    """自分で作ったモジュール（lunch.py など）を直したとき、新しい中身を読み込み直す。"""
    here = Path.cwd().resolve()
    for name, module in list(sys.modules.items()):
        file = getattr(module, "__file__", None)
        if file and name not in ("check", "checklib") and Path(file).resolve().parent == here:
            del sys.modules[name]


@register_cell_magic
def stage(line, cell):
    number = int(line)
    path = Path(check.FILES.get(number, f"stage{number}.py")).resolve()
    path.write_text(cell, encoding="utf-8")
    if number in check.INTERACTIVE:
        print("まず動かします。質問が出たら、答えを打って Enter を押します。\\n")
        forget_own_modules()
        get_ipython().run_cell(cell)
        print("\\nここからチェックです。決めた入力を、自動で流し込みます。\\n")
    check.check(number, path)


print("準備ができました。ステージ1に進みましょう。")
'''


def settings(folder):
    """chapter.json と、check.py の INTERACTIVE・FILES を読む。"""
    config = json.loads((folder / "chapter.json").read_text(encoding="utf-8"))
    values = {}
    for node in ast.parse((folder / "check.py").read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in ("INTERACTIVE", "FILES"):
            text = ast.unparse(node.value)
            values[node.targets[0].id] = set() if text == "set()" else ast.literal_eval(node.value)
    config["files"] = values.get("FILES", {})
    config["interactive"] = values.get("INTERACTIVE", set())
    return config


def cell(kind, text, number, **metadata):
    made = {"cell_type": kind, "id": f"cell-{number}", "metadata": metadata, "source": text.splitlines(keepends=True)}
    if kind == "code":
        made.update(execution_count=None, outputs=[])
    return made


def notebook(folder, number, config):
    shipped = {"checklib.py": LIBRARY.read_text(encoding="utf-8"),
               "check.py": (folder / "check.py").read_text(encoding="utf-8")}
    for name in config.get("data", []):
        shipped[name] = (folder / name).read_text(encoding="utf-8")
    setup = "#@title 準備（最初に ▶ を1回押す）\nFILES = " + repr(shipped) + "\n" + MAGIC.lstrip()
    cells = [
        cell("markdown", f"# 第{int(number)}回 {config['title']}\n\n"
             "最初に「ファイル」→「ドライブにコピーを保存」を選び、自分のコピーで進めます。\n\n"
             "コードを書いて ▶ を押すと、実行とチェックがまとめて行われます。"
             "`%%stage` の行は消さないでください。エラーの `line` の数字は、その次の行を1行目として数えます。", 0),
        cell("code", setup, 1, cellView="form"),
    ]
    edits = {}
    for name, before in config.get("edit", []):
        edits.setdefault(before, []).append(name)
    count = 2
    for stage, name in config["stages"].items():
        stage = int(stage)
        for file in edits.get(stage, []):
            text = (folder / file).read_text(encoding="utf-8")
            cells.append(cell("markdown", f"### {file}\n\nこのセルは `{file}` というファイルを作ります。"
                              "直したら ▶ を押して保存します。`%%writefile` の行は消さないでください。", count))
            cells.append(cell("code", f"%%writefile {file}\n{text}", count + 1))
            count += 2
        file = config["files"].get(stage, f"stage{stage}.py")
        cells.append(cell("markdown", f"## ステージ{stage}：{name}", count))
        cells.append(cell("code", f"%%stage {stage}\n{(folder / file).read_text(encoding='utf-8')}", count + 1))
        count += 2
    return {"nbformat": 4, "nbformat_minor": 5, "cells": cells,
            "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"},
                         "language_info": {"name": "python"}}}


def handouts(folder):
    """zip に入れるファイル。"""
    return sorted(path for path in folder.iterdir()
                  if path.is_file() and path.name != "chapter.json" and not path.name.startswith(("_", ".")))


if __name__ == "__main__":
    DIST.mkdir(exist_ok=True)
    for folder in sorted(ROOT.glob("chapter-*")):
        number = folder.name.split("-")[1]
        config = settings(folder)
        (DIST / f"{folder.name}.ipynb").write_text(
            json.dumps(notebook(folder, number, config), ensure_ascii=False, indent=1), encoding="utf-8")
        with zipfile.ZipFile(DIST / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
            for path in handouts(folder):
                archive.write(path, f"{folder.name}/{path.name}")
            archive.write(LIBRARY, f"{folder.name}/checklib.py")
        print(f"{folder.name}: zip と ipynb を作りました")
