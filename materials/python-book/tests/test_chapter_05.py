"""第5回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer, starter


class Chapter05(ChapterTest):
    chapter = "05"

    def test_stage1(self):
        self.fails(1, 'name = input("Name: ")\nprint("Hello, Taro!")\n', "「Aki」と入力したとき")
        self.fails(1, 'name = input("Name: ")\nage = input("Age: ")\nprint(name)\n', "まだ入力を待っています")
        self.passes(1, answer("05", "stage1.py"), "bell")

    def test_stage2(self):
        inside = answer("05", "stage2.py").replace('\nprint("Next, please.")', '\n    print("Next, please.")')
        self.fails(2, inside, "「curry」と入力したとき", "Next, please.")
        self.fails(2, answer("05", "stage2.py").replace("if item in prices:", "if item in prices"), "expected ':'")
        self.passes(2, answer("05", "stage2.py"), "ticket")

    def test_stage3(self):
        self.fails(3, starter("05", "stage3.py"), "IndentationError: expected an indented block", "line 5")
        half = starter("05", "stage3.py").replace('\nprint("Please', '\n    print("Please')
        self.fails(3, half, "IndentationError: unexpected indent", "line 8")
        fixed = half.replace('      print("Thank', '    print("Thank')
        self.fails(3, fixed, "「water」と入力したとき")
        self.passes(3, answer("05", "stage3.py"), "counter")


if __name__ == "__main__":
    unittest.main()
