"""ノートブックを IPython で最初から最後まで動かす（Colab の代わりの確かめ）。IPython が要る。

  python tools/run_notebook.py 05 --answers --input curry
    --answers  : 各ステージのセルを見本の答えに置き換えて動かす
    --input A  : セルの中で input() が呼ばれたときに返す答え（何度でも指定できる。足りなければ空文字）
"""
import builtins
import json
import os
import sys
import tempfile
from pathlib import Path

from IPython.core.interactiveshell import InteractiveShell

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build import settings  # noqa: E402

args = sys.argv[1:]
chapter = args.pop(0)
use_answers = "--answers" in args
answers = [args[i + 1] for i, word in enumerate(args) if word == "--input"]
files = settings(ROOT / f"chapter-{chapter}")["files"]
book = json.loads((ROOT / "dist" / f"chapter-{chapter}.ipynb").read_text(encoding="utf-8"))


def scripted(prompt=""):
    answer = answers.pop(0) if answers else ""
    print(f"{prompt}{answer}")
    return answer


builtins.input = scripted
os.chdir(tempfile.mkdtemp())
shell = InteractiveShell.instance()
for cell in book["cells"]:
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    first = source.splitlines()[0]
    if use_answers and first.startswith("%%stage"):
        number = int(first.split()[1])
        model = ROOT / "answers" / f"chapter-{chapter}" / files.get(number, f"stage{number}.py")
        if model.exists():
            source = f"{first}\n{model.read_text(encoding='utf-8')}"
    if use_answers and first.startswith("%%writefile"):
        model = ROOT / "answers" / f"chapter-{chapter}" / first.split()[1]
        if model.exists():
            source = f"{first}\n{model.read_text(encoding='utf-8')}"
    print(f"\n>>> {first[:60]}")
    shell.run_cell(source)
