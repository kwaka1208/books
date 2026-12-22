"""第4回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter04(ChapterTest):
    chapter = "04"

    def test_stage1(self):
        self.fails(1, 'prices = {"curry": 7}\nprint("curry: 7 dollars")\nprint("soup: 3 dollars")\n', "prices を")
        self.fails(1, answer("04", "stage1.py").replace('prices["soup"]', 'prices["Soup"]'), "KeyError: 'Soup'")
        self.passes(1, answer("04", "stage1.py"), "salt")

    def test_stage2(self):
        self.fails(2, answer("04", "stage2.py").replace("{prices[new_item]}", "6"), "new_price を 12")
        self.fails(2, answer("04", "stage2.py").replace('7, "ramen"', '7 "ramen"'),
                   "SyntaxError")
        self.passes(2, answer("04", "stage2.py"), "pepper")

    def test_stage3(self):
        self.fails(3, starter("04", "stage3.py"), "KeyError: 'Curry'", "line 5")
        self.fails(3, answer("04", "stage3.py").replace('prices["soup"] = 4', 'prices["Soup"] = 4'), "3 -> 4")
        self.passes(3, answer("04", "stage3.py"), "mug")


if __name__ == "__main__":
    unittest.main()
