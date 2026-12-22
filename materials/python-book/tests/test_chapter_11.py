"""第11回のチェックのテスト。"""
import unittest

from helper import ChapterTest, answer


class Chapter11(ChapterTest):
    chapter = "11"

    def test_stage1(self):
        no_file = 'print("Open: 11:30")\nprint("Close: 14:00")\nopen_time = "11:30"\nclose_time = "14:00"\n'
        self.fails(1, no_file, "log.txt ができていません")
        one_line = answer("11", "stage1.py").replace('    file.write(f"Close: {close_time}\\n")\n', "")
        self.fails(1, one_line, "log.txt の中身が違います")
        self.passes(1, answer("11", "stage1.py"), "ledger")

    def test_stage2(self):
        no_header = answer("11", "stage2.py").replace('    writer.writerow(["customer", "item", "price"])\n', "")
        self.fails(2, no_header, "orders.csv の1行目が違います")
        fixed = answer("11", "stage2.py").replace('{len(orders)} orders', '4 orders')
        self.fails(2, fixed, "orders を別の注文に変えて")
        self.passes(2, answer("11", "stage2.py"), "folder")

    def test_checks_leave_the_students_own_files(self):
        status, _, after = self.check(2, answer("11", "stage2.py"), read=["orders.csv"])
        self.assertEqual(status, 0)
        self.assertIn("Mio,ramen,8", after["orders.csv"])
        self.assertNotIn("Ren", after["orders.csv"])
        status, _, after = self.check(1, answer("11", "stage1.py"), read=["log.txt"])
        self.assertEqual(after["log.txt"], "Open: 11:30\nClose: 14:00\n")
        status, _, after = self.check(3, answer("11", "stage3.py"), read=["day1.csv"])
        self.assertIn("Kei,curry,7", after["day1.csv"])

    def test_stage3(self):
        fixed = 'print("Orders: 6")\nprint("Sales: 35 dollars")\nprint("Points: 19")\n'
        self.fails(3, fixed, "day1.csv を別の日の記録に変えて")
        missing = {"stage3.py": answer("11", "stage3.py").replace("day1.csv", "day2.csv")}
        self.fails(3, missing, "FileNotFoundError")
        self.fails(3, answer("11", "stage3.py").replace('int(row["price"])', 'row["price"]'), "TypeError")
        self.passes(3, answer("11", "stage3.py"), "pencil")


if __name__ == "__main__":
    unittest.main()
