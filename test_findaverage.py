#test_findaverage.py 

import unittest
from findaverage import findaverage

class TestFindAverage(unittest.TestCase):
    def test_findaverage(self):
        self.assertEqual(findaverage(3, 3, 3), 3.0)
        self.assertEqual(findaverage(-3, 3, 0), 0.0)
        self.assertEqual(findaverage(1, 2, 3), 2.0)
        self.assertEqual(findaverage(4, 5, 6), 5.0)
        self.assertEqual(findaverage(2, 2, 3), 2.333)
