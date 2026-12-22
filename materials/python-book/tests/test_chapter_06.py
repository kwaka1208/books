"""第6回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter06(ChapterTest):
    chapter = "06"

    def test_stage1(self):
        self.fails(1, starter("06", "stage1.py"), 'can only concatenate str (not "int") to str', "line 5")
        self.fails(1, 'price = 7\ncount = 3\nprint("Total: 21 dollars")\n', "price を 8")
        self.passes(1, answer("06", "stage1.py"), "coin")
        self.passes(1, answer("06", "stage1.py").replace('f"Total: {price * count} dollars"',
                                                         '"Total: " + str(price * count) + " dollars"'), "coin")

    def test_stage2(self):
        no_int = answer("06", "stage2.py").replace('int(input("How many: "))', 'input("How many: ")')
        self.fails(2, no_int, "Total: 14 dollars", "Total: 2222222 dollars")
        total_points = answer("06", "stage2.py").replace("round(price * 0.5) * count", "round(total * 0.5)")
        self.fails(2, total_points, "Points: 8")  # ポイントは1品ごとに計算する（合計からだと7点になる）
        self.passes(2, answer("06", "stage2.py"), "receipt")

    def test_stage3(self):
        self.fails(3, answer("06", "stage2.py"), "5行目が表示されていません", "Paid: 10")
        self.fails(3, answer("06", "stage3.py").replace("paid < total", "paid > total"), "Not enough")
        self.passes(3, answer("06", "stage3.py"), "wallet")


if __name__ == "__main__":
    unittest.main()
