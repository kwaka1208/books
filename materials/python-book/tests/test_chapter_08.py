"""第8回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer


class Chapter08(ChapterTest):
    chapter = "08"

    def test_stage1(self):
        fixed = answer("08", "stage1.py").replace('print(f"Open: {open_time}")', 'print("Open: 11:30")')
        self.fails(1, fixed, "open_time を '12:00'")
        self.passes(1, answer("08", "stage1.py"), "sign")

    def test_stage2(self):
        no_points = answer("08", "stage2.py").replace('print(f"Points: {points}")\n', "")
        self.fails(2, no_points, "Points: 10")
        total_once = answer("08", "stage2.py").replace("total = total + price * count", "total = price * count")
        self.fails(2, total_once, "Taro, your total is 17 dollars.")
        self.passes(2, answer("08", "stage2.py"), "shutter")

    def test_stage3(self):
        self.fails(3, answer("08", "stage2.py"), "Customer (or close): Taro")
        reset_outside = answer("08", "stage3.py").replace("    total = 0\n    points = 0\n", "").replace(
            "customers = 0\n", "customers = 0\ntotal = 0\npoints = 0\n")
        self.fails(3, reset_outside, "Aki, your total is 18 dollars.")
        self.passes(3, answer("08", "stage3.py"), "lantern")


if __name__ == "__main__":
    unittest.main()
