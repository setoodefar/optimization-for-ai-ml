"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_shrinkage(self):
        self.assertEqual(e.soft_threshold([-3,-1,0,1,3],1),[-2,0,0,0,2])
        report=e.counts()
        self.assertEqual(report,e.counts())
        self.assertEqual(len(report),3)
        self.assertEqual(report,sorted(report))
        self.assertLess(report[0],report[-1])
