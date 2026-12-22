"""第12回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter12(ChapterTest):
    chapter = "12"

    def test_stage1(self):
        self.fails(1, starter("12", "stage1.py"), "ValueError: invalid literal for int() with base 10: 'two'")
        self.passes(1, answer("12", "stage1.py"), "helmet")

    def test_stage2(self):
        self.fails(2, answer("12", "stage1.py"), "Sorry, no pizza today.")
        no_minimum = answer("12", "stage2.py").replace("        if count < 1:\n            print(\"Please type 1 or more.\")\n", "")
        self.fails(2, no_minimum, "Please type 1 or more.")
        self.passes(2, answer("12", "stage2.py"), "net")

    def test_stage3_needs_tests_for_every_function(self):
        self.fails(3, starter("12", "stage3.py"), "まだ何も表示されていません")
        only_points = starter("12", "stage3.py") + "".join(f"assert points({p}) == {round(p * 0.5)}\n" for p in (7, 8, 3, 6))
        self.fails(3, only_points + 'print("All tests passed.")\n', "関数 total を確かめる assert がありません")

    def test_stage3_tests_must_catch_kaito(self):
        even_only = starter("12", "stage3.py") + (
            "assert points(8) == 4\nassert points(4) == 2\nassert total([\"curry\", \"soup\"]) == 10\n"
            "assert total([]) == 0\nassert total_points([\"ramen\"]) == 4\nprint(\"All tests passed.\")\n")
        self.fails(3, even_only, "points を『値段 // 2』に")
        self.passes(3, answer("12", "stage3.py"), "lock")

    def test_stage3_a_wrong_expectation_is_explained(self):
        wrong = answer("12", "stage3.py").replace("points(3) == 2", "points(3) == 1")
        self.fails(3, wrong, "AssertionError", "テストの「正しい値」")


if __name__ == "__main__":
    unittest.main()
