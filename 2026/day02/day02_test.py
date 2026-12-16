import unittest
from advent2pt1 import get_code, run_bot, start as start01


class TestAdventDay2(unittest.TestCase):
    # #### test 1 ####
    def test_get_code(self):
        self.assertEqual(get_code("day02_test01.txt"), ['r', 'o', 'y', 'g', 'b', 'v'])

    def test_run_bot(self):
        self.assertEqual(run_bot(['r', 'o', 'y', 'g', 'b', 'v']), 11)

    def test_start(self):
        self.assertEqual(start01("day02_test01.txt"), 11)

    # #### test 2 ####
    def test_get_code(self):
        self.assertEqual(get_code("day02_test02.txt"), ["v", "b", "g", "y", "o", "r"])

    def test_run_bot(self):
        self.assertEqual(run_bot(["v", "b", "g", "y", "o", "r"]), 30)

    def test_start(self):
        self.assertEqual(start01("day02_test02.txt"), 30)

    # #### test 3 ####
    def test_get_code(self):
        self.assertEqual(get_code("day02_test03.txt"), ["v", "v", "v", "v", "v", "v"])

    def test_run_bot(self):
        self.assertEqual(run_bot(["v", "v", "v", "v", "v", "v"]), 35)

    def test_start(self):
        self.assertEqual(start01("day02_test03.txt"), 35)


#########
# start #
#########
if __name__ == "__main__":
    unittest.main()