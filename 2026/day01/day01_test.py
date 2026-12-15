import unittest
from advent1pt1 import start as start01, get_input, parse_input, find_max_3
from advent1pt2 import start as start02, find_min_3


class TestAdventDay1(unittest.TestCase):
    def test_get_input(self):
        answer = ["57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43", "76", "43", "78", "57", "45", "57", "76", "43", "43", "76"]
        self.assertEqual(get_input("day01_test.txt"), answer)

    def test_parse_input(self):
        answer = {"57": 6, "55": 1, "76": 4, "78": 3, "45": 2, "43": 5}
        self.assertEqual(parse_input(get_input("day01_test.txt")), answer)

    def test_find_max_3(self):
        answer = 186276
        self.assertEqual(find_max_3(parse_input(get_input("day01_test.txt"))), answer)

    def test_find_min_3(self):
        answer = 193050
        self.assertEqual(find_min_3(parse_input(get_input("day01_test.txt"))), answer)

    def test_start(self):
        answer = 186276
        self.assertEqual(start01("day01_test.txt"), answer)

    def test_start02(self):
        answer = 193050
        self.assertEqual(start02("day01_test.txt"), answer)



#########
# start #
#########
if __name__ == "__main__":
    unittest.main()
