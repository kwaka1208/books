"""見本の答えを一時フォルダで動かし、画面に出たものを表示する（原稿に載せる実行結果を確かめる）。

  python3 tools/show.py 05 2 curry 2      第5回ステージ2の見本を、入力 curry, 2 で動かす
  python3 tools/show.py 05 2 --check      見本をチェックに通す
  python3 tools/show.py 05 2 --file x.py  見本の代わりに x.py を動かす
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "common"))
import checklib  # noqa: E402

chapter, stage, *rest = sys.argv[1:]
own = rest[rest.index("--file") + 1] if "--file" in rest else None
rest = [word for word in rest if word != "--file" and word != own]
with tempfile.TemporaryDirectory() as folder:
    for source in (ROOT / f"chapter-{chapter}", ROOT / "answers" / f"chapter-{chapter}"):
        for path in source.iterdir():
            if path.is_file():
                shutil.copy(path, folder)
    shutil.copy(ROOT / "common" / "checklib.py", folder)
    target = Path(folder, f"stage{stage}.py")
    if own:
        shutil.copy(own, target)
    if rest == ["--check"]:
        subprocess.run([sys.executable, "check.py", "--stage", stage], cwd=folder)
    else:
        try:
            checklib.run(target, rest or None, need_output=False)
        except checklib.Stop as stop:
            print(stop)
