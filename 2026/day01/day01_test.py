import unittest
from advent1pt1 import start as start01, get_input, parse_input, find_max_3


class TestAdventDay1(unittest.TestCase):
    def test_parse_input(self):
        answer = []
        self.assertEqual(parse_input(get_input("day01_test.txt")), answer)

    def test_find_max_3(self):
        answer = 186276
        self.assertEqual(find_max_3(parse_input(get_input("day01_test.txt"))), answer)

    def test_start(self):
        self.assertNoError(start01("day01_test.txt"))


#########
# start #
#########
if __name__ == "__main__":
    unittest.main()
