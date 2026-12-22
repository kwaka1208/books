"""第13回のチェックのテスト。"""
import importlib.util
import unittest

from helper import ChapterTest, answer, starter

HAS_MATPLOTLIB = importlib.util.find_spec("matplotlib") is not None


class Chapter13(ChapterTest):
    chapter = "13"

    def test_stage1(self):
        no_zero = ('orders = ["curry", "soup", "curry", "ramen", "soup", "curry"]\n'
                   'print("curry: 3")\nprint("ramen: 1")\nprint("salad: 0")\nprint("soup: 2")\nprint("sandwich: 0")\n')
        self.fails(1, no_zero, "orders を")
        self.passes(1, answer("13", "stage1.py"), "chart")

    def test_stage2(self):
        fixed = answer("13", "stage2.py").replace('print(f"Best: {best}")', 'print("Best: curry")')
        self.fails(2, fixed, "week.csv を別の週の記録に変えて", "Best: ramen")
        self.passes(2, answer("13", "stage2.py"), "ribbon")

    def test_stage3(self):
        if HAS_MATPLOTLIB:
            no_save = answer("13", "stage3.py").replace('plt.savefig("report.png")\n', "")
            self.fails(3, no_save, "report.png ができていません")
            self.passes(3, answer("13", "stage3.py"), "crayon")
        else:
            # matplotlib のない環境では、入れ方を案内する
            self.fails(3, answer("13", "stage3.py"), "python3 -m pip install matplotlib")
        self.fails(3, starter("13", "stage3.py"), "まだ何も表示されていません" if HAS_MATPLOTLIB
                   else "matplotlib が入っていません")


if __name__ == "__main__":
    unittest.main()
