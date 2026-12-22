"""第14回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter

MODEL = answer("14", "lunch.py")


class Chapter14(ChapterTest):
    chapter = "14"

    def test_stage1(self):
        own = ('prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}\n'
               'import lunch\nlunch.show_menu()\nprint("curry: 4 points")\nprint("soup: 2 points")\n')
        self.fails(1, own, "辞書があります")
        self.fails(1, 'lunch.show_menu()\n', "NameError: name 'lunch' is not defined")
        self.passes(1, answer("14", "stage1.py"), "parcel")

    def test_stage2(self):
        self.fails(2, starter("14", "stage2.py"), "def があります")
        # lunch.py に移していない
        self.fails(2, answer("14", "stage2.py"), "AttributeError: module 'lunch' has no attribute 'show_receipt'")
        self.passes(2, {"stage2.py": answer("14", "stage2.py"), "lunch.py": MODEL}, "bridge")

    def test_stage3(self):
        self.fails(3, starter("14", "README.md"), "「（ここに…）」の行")
        no_files = answer("14", "README.md").replace("lunch.py", "部品のファイル")
        self.fails(3, no_files, "lunch.py が何のファイルか")
        self.fails(3, answer("14", "README.md").replace("## 作った人", "## 作者"), "見出し「## 作った人」がありません")
        self.passes(3, {"README.md": answer("14", "README.md")}, "compass")

    def check(self, stage, files, read=()):
        if stage == 3 and isinstance(files, str):
            files = {"README.md": files}
        return super().check(stage, files, read)


if __name__ == "__main__":
    unittest.main()
