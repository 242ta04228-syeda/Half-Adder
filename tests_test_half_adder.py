import unittest
from half_adder import half_adder


class TestHalfAdder(unittest.TestCase):

    def test_00(self):
        self.assertEqual(half_adder(0, 0), (0, 0))

    def test_01(self):
        self.assertEqual(half_adder(0, 1), (1, 0))

    def test_10(self):
        self.assertEqual(half_adder(1, 0), (1, 0))

    def test_11(self):
        self.assertEqual(half_adder(1, 1), (0, 1))


if __name__ == "__main__":
    unittest.main()