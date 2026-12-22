"""第1回のチェックのテスト。 python3 -m unittest discover tests"""
import unittest

from helper import ChapterTest, answer, starter

BROKEN = starter("01", "stage2.py")
FIX_3 = BROKEN.replace("）", ")")
FIX_4 = FIX_3.replace("11:30)", '11:30")')
FIX_2 = FIX_4.replace("Print", "print")
BADGE = 'print("-" * 24)\nprint(" INTERN")\nprint(" Name: Taro")\nprint(" Team: Northwind Lunch")\nprint("-" * {})\n'


class Chapter01(ChapterTest):
    chapter = "01"

    def test_stage1(self):
        self.fails(1, "# まだ\n", "まだ何も表示されていません")
        self.fails(1, 'print("Good Morning, Northwind!")', "左から6文字目")
        self.passes(1, 'print("Good morning, Northwind!")', "spoon")

    def test_stage2_errors_come_in_order_3_4_2(self):
        self.fails(2, BROKEN, "line 3")
        self.fails(2, FIX_3, "line 4")
        self.fails(2, FIX_4, "line 2")
        self.passes(2, FIX_2, "tray")
        self.assertEqual(FIX_2.replace("# この下に書きましょう\n", ""), answer("01", "stage2.py"))

    def test_stage3(self):
        self.fails(3, BADGE.format(23), "今は23個")
        self.passes(3, BADGE.format(24), "apron")
        self.passes(3, answer("01", "stage3.py"), "apron")
        self.passes(1, answer("01", "stage1.py"), "spoon")


if __name__ == "__main__":
    unittest.main()
