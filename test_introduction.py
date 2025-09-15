#test_introduction.py
import unittest
from io import StringIO
import sys
from introduction import introduction

class TestIntroduction(unittest.TestCase):
    def test_prints_introduction(self):
        #capture the printed output
        captured_output = StringIO()
        sys.stdout = captured_output

        #call the introduction function
        introduction()

        #Restore stdout
        sys.stdout = sys.__stdout__

        #check if full output matches expected
        expected_output = (
            "Welcome to the Average Comparison Program!!\n"
            "This program allows you to enter sets of three integers.\n"
            "For each set, it will calculate the average and compare each number to that average.\n"
            "It will tell you whether each number is below, equal to, or above the average.\n"
            "At the end, it will tell you how many sets of data you entered.\n"
            "To stop entering sets, type the special combination: 444 444 444\n"
            "Author: Lisa Temirova\n"
            + '-' * 60 + '\n'
        )
        self.assertEqual(captured_output.getvalue().strip(), expected_output.strip())
