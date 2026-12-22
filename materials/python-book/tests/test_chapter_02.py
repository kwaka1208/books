"""第2回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter02(ChapterTest):
    chapter = "02"

    def test_stage1(self):
        self.fails(1, starter("02", "stage1.py"), "2行目が表示されていません")
        self.fails(1, starter("02", "stage1.py") + 'print("Today: curry")\n', "today を 'soup'", "直接書いて")
        self.fails(1, starter("02", "stage1.py") + 'print("Today: " + todya)\n', "NameError", "line 6")
        self.passes(1, answer("02", "stage1.py"), "plate")

    def test_stage2(self):
        fixed = ('today = "ramen"\nprice = 8\nopen_time = "11:30"\nprint("=== Northwind Lunch ===")\n'
                 'print("Today: " + today)\nprint("Price: 8 dollars")\nprint("Open: " + open_time)\n')
        self.fails(2, fixed, "price を 4", "3行目が違います")
        self.fails(2, answer("02", "stage2.py").replace("price = 8\n", ""), "NameError")
        self.passes(2, answer("02", "stage2.py"), "chalk")

    def test_stage3(self):
        self.fails(3, answer("02", "stage3.py").replace('"-" * width', '"-" * 24'), "width を 30")
        self.fails(3, answer("02", "stage3.py").replace("nickname", "name"), "変数 nickname が見つかりません")
        self.passes(3, answer("02", "stage3.py").replace('"Taro"', '"Kei"'), "lanyard")


if __name__ == "__main__":
    unittest.main()
