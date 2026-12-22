"""第3回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter03(ChapterTest):
    chapter = "03"

    def test_stage1(self):
        self.fails(1, starter("03", "stage1.py"), "まだ何も表示されていません")
        self.fails(1, answer("03", "stage1.py").replace("menu[2]", "menu[3]"), "2行目が違います")
        self.fails(1, 'menu = ["curry"]\nprint("No.1: curry")\nprint("No.3: salad")\n', "menu を")
        self.passes(1, answer("03", "stage1.py"), "fork")

    def test_stage2(self):
        self.fails(2, answer("03", "stage2.py").replace('print("Added: " + new_item)', 'print("Added: udon")'),
                   "new_item を 'pasta'")
        self.fails(2, answer("03", "stage2.py").replace("menu[4]", "menu[5]"), "IndexError")
        self.passes(2, answer("03", "stage2.py"), "napkin")

    def test_stage3(self):
        self.fails(3, starter("03", "stage3.py"), "IndexError", "line 4")
        self.fails(3, answer("03", "stage3.py").replace('menu.remove("ramen")\n', ""), "3行目が違います")
        self.passes(3, answer("03", "stage3.py"), "ladle")


if __name__ == "__main__":
    unittest.main()
