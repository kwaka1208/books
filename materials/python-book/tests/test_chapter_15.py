"""第15回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter

FINAL = answer("15", "stage1.py")


class Chapter15(ChapterTest):
    chapter = "15"

    def test_stage1(self):
        self.fails(1, starter("15", "stage1.py"), "まだ何も表示されていません")
        no_csv = FINAL[:FINAL.index("# 4. 記録")] + 'print("Saved: orders.csv")\n'
        self.fails(1, no_csv, "orders.csv ができていません")
        self.passes(1, FINAL, "badge")

    def test_stage2(self):
        self.fails(2, {"presentation.md": starter("15", "presentation.md")}, "「## 作ったもの」の下が空です")
        self.passes(2, {"presentation.md": answer("15", "presentation.md")}, "harbor")

    def test_stage3(self):
        self.fails(3, {"stage1.py": FINAL, "stage3.py": FINAL}, "stage1.py と同じプログラムです")
        changed = FINAL.replace('print("Thank you!")', 'print("Thanks!")')
        self.fails(3, {"stage1.py": FINAL, "stage3.py": changed}, "今までの動きは変えない")
        self.passes(3, {"stage1.py": FINAL, "stage3.py": answer("15", "stage3.py")}, "sunrise")


if __name__ == "__main__":
    unittest.main()
