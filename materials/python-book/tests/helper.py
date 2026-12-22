"""各回のテストで共通に使う部品。"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "common" / "checklib.py"


def starter(chapter, name):
    """配る課題ファイルの中身。"""
    return (ROOT / f"chapter-{chapter}" / name).read_text(encoding="utf-8")


class ChapterTest(unittest.TestCase):
    chapter = "01"

    def check(self, stage, files, read=()):
        """配るファイル一式を一時フォルダに置き、files で上書きしてから check.py を動かす。

        files は、stageN.py の中身（文字列）か、{ファイル名: 中身} の辞書。
        read にファイル名を渡すと、チェックのあとのそのファイルの中身も返す。
        """
        if isinstance(files, str):
            files = {f"stage{stage}.py": files}
        with tempfile.TemporaryDirectory() as folder:
            for path in (ROOT / f"chapter-{self.chapter}").iterdir():
                if path.is_file():
                    shutil.copy(path, folder)
            shutil.copy(LIBRARY, folder)
            for name, text in files.items():
                Path(folder, name).write_text(text, encoding="utf-8")
            done = subprocess.run([sys.executable, "-X", "utf8", "check.py", "--stage", str(stage)],
                                  cwd=folder, capture_output=True, encoding="utf-8", timeout=60)
            left = sorted(path.name for path in Path(folder).glob("_check_*"))
            after = {name: Path(folder, name).read_text(encoding="utf-8") for name in read}
        self.assertEqual(left, [], "チェック用の一時ファイルが残っている")
        if read:
            return done.returncode, done.stdout + done.stderr, after
        return done.returncode, done.stdout + done.stderr

    def expect(self, stage, files, passed, *texts):
        status, output = self.check(stage, files)
        self.assertEqual(status == 0, passed, output)
        for text in texts:
            self.assertIn(text, output)
        self.assertEqual("合言葉" in output, passed, output)
        return output

    def passes(self, stage, files, word):
        return self.expect(stage, files, True, word)

    def fails(self, stage, files, *texts):
        return self.expect(stage, files, False, *texts)


def answer(chapter, name):
    """見本の答え（answers/chapter-XX/）の中身。"""
    return (ROOT / "answers" / f"chapter-{chapter}" / name).read_text(encoding="utf-8")
