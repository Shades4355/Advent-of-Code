import unittest
from advent3pt1 import get_input, count_squares, find_square, start as start01


class TestDay03(unittest.TestCase):
    # 1 square each
    test01 = [["#", ".", ".", ".", "#"], [".", ".", ".", ".", "."], [".", ".", ".", ".", "."], [".", ".", ".", ".", "."], ["#", ".", ".", ".", "#"]]
    test02 = [[".", "#", ".", ".", "#"], [".", ".", ".", ".", "."], [".", ".", ".", ".", "."], [".", "#", ".", ".", "#"], [".", ".", ".", ".", "."]]
    test03 = [["#", ".", "#", "#", "#"], [".", "#", "#", ".", "#"], ["#", "#", ".", "#", "#"], [".", "#", ".", "#", "."], [".", "#", "#", ".", "#"]]

    # 2 squares each


    def test_get_input(self):
        self.assertEqual(get_input("test_inputs/one_square/day03_test01.txt"), test01)
        self.assertEqual(get_input("test_inputs/one_square/day03_test02.txt"), test02)
        self.assertEqual(get_input("test_inputs/one_square/day03_test03.test03.txt"), test03)


#########
# Start #
#########
if __name__ == "__main__":
    unittest.main()