"""第10回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter10(ChapterTest):
    chapter = "10"

    def test_stage1(self):
        printing = answer("10", "stage1.py").replace("return round(price * 0.5)", "print(round(price * 0.5))")
        self.fails(1, printing, "print ではなく return で返しましょう")
        wrong = answer("10", "stage1.py").replace("round(price * 0.5)", "price // 2")
        self.fails(1, wrong, "points(7) の戻り値が違います")
        self.passes(1, answer("10", "stage1.py"), "whisk")

    def test_stage2(self):
        self.fails(2, starter("10", "stage2.py"), "まだ何も表示されていません")
        again = answer("10", "stage2.py").replace("result + points(prices[item])", "result + round(prices[item] * 0.5)")
        self.fails(2, again, "total_points の中で、関数 points を使いましょう")
        early = answer("10", "stage2.py").replace("        result = result + prices[item]\n    return result",
                                                    "        result = result + prices[item]\n        return result", 1)
        self.fails(2, early, 'total(["curry", "soup"]) の戻り値が違います')
        self.passes(2, answer("10", "stage2.py"), "scale")

    def test_stage3(self):
        self.fails(3, starter("10", "stage3.py"), "NameError: name 'show_receipt' is not defined")
        self.passes(3, answer("10", "stage3.py"), "spice")


if __name__ == "__main__":
    unittest.main()
