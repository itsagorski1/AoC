import unittest

from day2pt1 import calc_distance, evaluate_program

class TestDay02(unittest.TestCase):
    def test_evaluate_distance(self):
        self.assertEqual(calc_distance(cur='r', dest='o'), 1)
        self.assertEqual(calc_distance(cur='r', dest='r'), 6)
        self.assertEqual(calc_distance(cur='o', dest='g'), 2)

    def test_program(self):
        self.assertEqual(evaluate_program(p='obbvb'), 16)
        self.assertEqual(evaluate_program(p='roygbv'), 11)
        self.assertEqual(evaluate_program(p='vbgyor'), 30)
        self.assertEqual(evaluate_program(p='vvvvvv'), 35)

if __name__ == '__main__':
    unittest.main()
