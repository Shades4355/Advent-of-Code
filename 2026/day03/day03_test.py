import unittest
from advent3pt1 import get_input, count_squares, find_square, start as start01
from advent3pt2 import find_square02, start as start02, count_squares02


class TestDay03(unittest.TestCase):
    # 1 square each
    test01 = [["#", ".", ".", ".", "#"], [".", ".", ".", ".", "."], [".", ".", ".", ".", "."], [".", ".", ".", ".", "."], ["#", ".", ".", ".", "#"]]
    test02 = [[".", "#", ".", ".", "#"], [".", ".", ".", ".", "."], [".", ".", ".", ".", "."], [".", "#", ".", ".", "#"], [".", ".", ".", ".", "."]]
    test03 = [["#", ".", "#", "#", "#"], [".", "#", "#", ".", "#"], ["#", "#", ".", "#", "#"], [".", "#", ".", "#", "."], [".", "#", "#", ".", "#"]]
    # 2 squares each
    test04 = [["#", ".", ".", "#"], [".", "#", "#", "."], [".", "#", "#", "."], ["#", ".", ".", "#"]]
    test05 = [["#", ".", ".", ".", "#"], [".", ".", ".", ".", "."], [".", ".", "#", ".", "#"], [".", ".", ".", ".", "."], ["#", ".", "#", ".", "#"]]
    test06 = [[".", "#", "#", ".", "."], [".", "#", "#", ".", "#"], [".", ".", ".", ".", "."], ["#", ".", "#", "#", "."], [".", ".", "#", "#", "."]]
    # 5 squares
    test07 = [["#", ".", "#", ".", "#"], [".", ".", ".", ".", "."], ["#", ".", "#", ".", "#"], [".", ".", ".", ".", "."], ["#", ".", "#", ".", "#"]]
    # 30 squares
    test08 = [["#", "#", "#", "#", "#"], ["#", "#", "#", "#", "#"], ["#", "#", "#", "#", "#"], ["#", "#", "#", "#", "#"], ["#", "#", "#", "#", "#"]]

    def test_get_input(self):
        # 1 square each
        self.assertEqual(get_input("test_inputs/one_square/day03_test01.txt"), self.test01)
        self.assertEqual(get_input("test_inputs/one_square/day03_test02.txt"), self.test02)
        self.assertEqual(get_input("test_inputs/one_square/day03_test03.txt"), self.test03)
        # 2 squares each
        self.assertEqual(get_input("test_inputs/two_squares/day03_test04.txt"), self.test04)
        self.assertEqual(get_input("test_inputs/two_squares/day03_test05.txt"), self.test05)
        self.assertEqual(get_input("test_inputs/two_squares/day03_test06.txt"), self.test06)
        # 5 squares each
        self.assertEqual(get_input("test_inputs/five_squares/day03_test07.txt"), self.test07)
        # 30 squares each
        self.assertEqual(get_input("test_inputs/thirty_squares/day03_test08.txt"), self.test08)

    def test_find_square(self):
        # test 1 squares
        self.assertTrue(find_square(self.test01, [0, 0], 1))
        self.assertFalse(find_square(self.test01, [0, 0], 2)) # second pass should fail
        self.assertFalse(find_square(self.test01, [0, 4], 1))
        self.assertFalse(find_square(self.test01, [4, 0], 1)) # bottom row should always fail
        self.assertFalse(find_square(self.test01, [4, 4], 1)) # bottom right corner should always fail

        self.assertTrue(find_square(self.test02, [0, 1], 1))
        self.assertFalse(find_square(self.test02, [0, 1], 2)) # second pass should fail
        self.assertFalse(find_square(self.test02, [0, 4], 1)) # bottom right corner should always fail

        self.assertFalse(find_square(self.test03, [1, 1], 1))
        self.assertTrue(find_square(self.test03, [1, 1], 2))
        self.assertFalse(find_square(self.test03, [1, 1], 3))
        self.assertFalse(find_square(self.test03, [0, 0], 1))
        self.assertFalse(find_square(self.test03, [0, 0], 2))
        self.assertFalse(find_square(self.test03, [0, 0], 3))
        self.assertFalse(find_square(self.test03, [0, 0], 4))

        # test 2 squares
        self.assertTrue(find_square(self.test04, [0, 0], 1))
        self.assertFalse(find_square(self.test04, [0, 0], 2))
        self.assertTrue(find_square(self.test04, [1, 1], 1))
        self.assertFalse(find_square(self.test04, [1, 1], 2))
        self.assertFalse(find_square(self.test04, [2, 1], 1))
        self.assertFalse(find_square(self.test04, [3, 0], 1))
        self.assertFalse(find_square(self.test04, [3, 3], 1))

        self.assertTrue(find_square(self.test05, [0, 0], 1))
        self.assertFalse(find_square(self.test05, [0, 0], 2))
        self.assertTrue(find_square(self.test05, [2, 2], 1))
        self.assertFalse(find_square(self.test05, [2, 2], 2))
        self.assertFalse(find_square(self.test05, [0, 4], 1))
        self.assertFalse(find_square(self.test05, [4, 0], 1))
        self.assertFalse(find_square(self.test05, [4, 4], 1))

        self.assertTrue(find_square(self.test06, [0, 1], 1))
        self.assertFalse(find_square(self.test06, [0, 1], 2))
        self.assertTrue(find_square(self.test06, [3, 2], 1))
        self.assertFalse(find_square(self.test06, [3, 2], 2))
        self.assertFalse(find_square(self.test06, [3, 0], 1))

        # test 5 squares
        self.assertTrue(find_square(self.test07, [0, 0], 1))
        self.assertTrue(find_square(self.test07, [0, 0], 2))
        self.assertFalse(find_square(self.test07, [0, 0], 3))
        self.assertTrue(find_square(self.test07, [0, 2], 1))
        self.assertFalse(find_square(self.test07, [0, 2], 2))
        self.assertTrue(find_square(self.test07, [2, 0], 1))
        self.assertFalse(find_square(self.test07, [2, 0], 2))
        self.assertFalse(find_square(self.test07, [4, 0], 1))

        # test 30 squares
        self.assertTrue(find_square(self.test08, [0, 0], 1))
        self.assertTrue(find_square(self.test08, [0, 0], 2))
        self.assertTrue(find_square(self.test08, [0, 0], 3))
        self.assertTrue(find_square(self.test08, [0, 0], 4))
        self.assertFalse(find_square(self.test08, [0, 0], 5))
        self.assertFalse(find_square(self.test08, [4, 0], 1))
        self.assertFalse(find_square(self.test08, [4, 4], 1))

    def test_find_square02(self):
        # test 1 square
        self.assertTrue(find_square02(get_input("test_inputs/one_square/day03_test09.txt"), [0, 1], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test09.txt"), [0, 1], 1, [[1, 4]])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test09.txt"), [0, 1], 2, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test09.txt"), [1, 4], 1, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/one_square/day03_test10.txt"), [0, 2], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test10.txt"), [0, 2], 2, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test10.txt"), [4, 2], 1, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/one_square/day03_test11.txt"), [0, 4], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test11.txt"), [0, 4], 2, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test11.txt"), [2, 0], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/one_square/day03_test11.txt"), [6, 2], 1, [])[0])

        # test 6 squares
        self.assertTrue(find_square02(get_input("test_inputs/six_squares/day03_test12.txt"), [0, 0], 1, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/six_squares/day03_test12.txt"), [0, 0], 2, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/six_squares/day03_test12.txt"), [6, 0], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/six_squares/day03_test12.txt"), [6, 6], 1, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/six_squares/day03_test13.txt"), [0, 2], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/six_squares/day03_test13.txt"), [0, 2], 2, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/six_squares/day03_test13.txt"), [6, 4], 1, [])[0])

        # test 5 squares
        self.assertTrue(find_square02(get_input("test_inputs/five_squares/day03_test14.txt"), [1, 1], 2, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/five_squares/day03_test14.txt"), [1, 1], 1, [])[0])
        self.assertFalse(find_square02(get_input("test_inputs/five_squares/day03_test14.txt"), [0, 0], 1, [])[0])

        # test 196 squares
        self.assertTrue(find_square02(get_input("test_inputs/day03_test15.txt"), [0, 0], 1, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/day03_test15.txt"), [0, 0], 2, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/day03_test15.txt"), [0, 0], 3, [])[0])
        self.assertTrue(find_square02(get_input("test_inputs/day03_test15.txt"), [0, 0], 6, [])[0])

    def test_count_squares(self):
        # 1 squares each
        self.assertEqual(count_squares(self.test01, find_square), 1)
        self.assertEqual(count_squares(self.test02, find_square), 1)
        self.assertEqual(count_squares(self.test03, find_square), 1)

        # 2 squares each
        self.assertEqual(count_squares(self.test04, find_square), 2)
        self.assertEqual(count_squares(self.test05, find_square), 2)
        self.assertEqual(count_squares(self.test06, find_square), 2)

        # 5 squares each
        self.assertEqual(count_squares(self.test07, find_square), 5)

        # 30 squares each
        self.assertEqual(count_squares(self.test08, find_square), 30)

    def test_count_squares02(self):
        # 1 square each
        self.assertEqual(count_squares02(get_input("test_inputs/one_square/day03_test09.txt")), 1)
        self.assertEqual(count_squares02(get_input("test_inputs/one_square/day03_test10.txt")), 1)
        self.assertEqual(count_squares02(get_input("test_inputs/one_square/day03_test11.txt")), 1)

        # 6 squares each
        self.assertEqual(count_squares02(get_input("test_inputs/six_squares/day03_test12.txt")), 6)
        self.assertEqual(count_squares02(get_input("test_inputs/six_squares/day03_test13.txt")), 6)

        # 5 squares each
        self.assertEqual(count_squares02(get_input("test_inputs/five_squares/day03_test14.txt")), 5)

        # 196 squares each
        self.assertEqual(count_squares02(get_input("test_inputs/day03_test15.txt")), 196)


    def test_start01(self):
        self.assertEqual(start01("test_inputs/one_square/day03_test01.txt"), 1)
        self.assertEqual(start01("test_inputs/two_squares/day03_test04.txt"), 2)
        self.assertEqual(start01("test_inputs/five_squares/day03_test07.txt"), 5)
        self.assertEqual(start01("test_inputs/thirty_squares/day03_test08.txt"), 30)

    def test_start02(self):
        # 1 square each
        self.assertEqual(start02("test_inputs/one_square/day03_test01.txt"), 1)
        self.assertEqual(start02("test_inputs/one_square/day03_test09.txt"), 1)
        self.assertEqual(start02("test_inputs/one_square/day03_test10.txt"), 1)
        self.assertEqual(start02("test_inputs/one_square/day03_test11.txt"), 1)

        # 6 squares each
        self.assertEqual(start02("test_inputs/six_squares/day03_test12.txt"), 6)
        self.assertEqual(start02("test_inputs/six_squares/day03_test13.txt"), 6)

        # 5 squares each
        self.assertEqual(start02("test_inputs/five_squares/day03_test14.txt"), 5)

        # 196 squares each
        self.assertEqual(start02("test_inputs/six_square/day03_test15.txt"), 196)


#########
# Start #
#########
if __name__ == "__main__":
    unittest.main()