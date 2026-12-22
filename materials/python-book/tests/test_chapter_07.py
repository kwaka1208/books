"""第7回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter

LINE_BY_LINE = ('menu = ["curry", "ramen", "salad", "soup", "sandwich"]\n'
                'print("- " + menu[0])\nprint("- " + menu[1])\nprint("- " + menu[2])\n'
                'print("- " + menu[3])\nprint("- " + menu[4])\n')


class Chapter07(ChapterTest):
    chapter = "07"

    def test_stage1(self):
        self.fails(1, starter("07", "stage1.py"), "まだ何も表示されていません")
        self.fails(1, LINE_BY_LINE, "for を使って")
        self.fails(1, answer("07", "stage1.py").replace("    print", "print"), "IndentationError")
        self.passes(1, answer("07", "stage1.py"), "queue")

    def test_stage2(self):
        forever = answer("07", "stage2.py").replace('    item = input("Order (or done): ")\nprint', "print")
        self.fails(2, forever, "止まらないくり返し")
        no_board = answer("07", "stage2.py").replace('for item in prices:\n    print(f"{item}: {prices[item]} dollars")\n', "")
        self.fails(2, no_board, "2行目が違います")
        self.passes(2, answer("07", "stage2.py"), "rush")

    def test_stage3(self):
        fixed = answer("07", "stage3.py").replace('print(f"Orders: {len(orders)}")', 'print("Orders: 5")')
        self.fails(3, fixed, "orders を", "Orders: 4")
        self.passes(3, answer("07", "stage3.py"), "steam")


if __name__ == "__main__":
    unittest.main()
