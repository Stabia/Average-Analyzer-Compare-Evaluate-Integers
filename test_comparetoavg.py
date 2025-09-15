#test_comparetoavg.py

import unittest
from comparetoavg import comparetoavg

class TestCompareToAvg(unittest.TestCase):
    def test_comparetoavg_basic_logic(self):
        avg = findaverage(2, 2, 2)
        comparetoavg(2, 2, 2, avg)
        avg = findaverage(1, 2, 3)
        comparetoavg(1, 2, 3, avg)
        avg = findaverage(4, 5, 6)
        comparetoavg(4, 5, 6, avg)
        
