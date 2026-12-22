"""第9回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter09(ChapterTest):
    chapter = "09"

    def test_stage1(self):
        no_function = 'print("-" * 24)\nprint("Northwind Lunch")\nprint("-" * 24)\n'
        self.fails(1, no_function, "関数 show_line が見つかりません")
        call_first = 'show_line()\n\ndef show_line():\n    print("-" * 24)\n'
        self.fails(1, call_first, "NameError: name 'show_line' is not defined")
        self.fails(1, answer("09", "stage1.py").replace('show_line()\nprint("Northwind', 'print("Northwind'),
                   "2回呼んで")
        self.passes(1, answer("09", "stage1.py"), "recipe")

    def test_stage2(self):
        self.fails(2, starter("09", "stage2.py"), "関数 show_menu が見つかりません")
        half = answer("09", "stage2.py").replace(
            'prices["udon"] = 6\nshow_menu()',
            'prices["udon"] = 6\nprint("=== Northwind Lunch ===")\nfor item in prices:\n'
            '    print(f"{item}: {prices[item]} dollars")')
        self.fails(2, half, "関数の外に、まだ for が残っています")
        self.passes(2, answer("09", "stage2.py"), "label")

    def test_stage3(self):
        self.fails(3, starter("09", "stage3.py"), "関数 show_menu が見つかりません")
        no_help = answer("09", "stage3.py").replace('    elif item == "help":\n        show_help()\n', "")
        self.fails(3, no_help, "Commands: menu, help, done")
        self.passes(3, answer("09", "stage3.py"), "kettle")


if __name__ == "__main__":
    unittest.main()
