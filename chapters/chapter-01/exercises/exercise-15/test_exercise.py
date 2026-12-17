"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_problem(self):
        self.assertEqual(e.objective(1,2),9)
        self.assertEqual(tuple(e.minimizer()),(0,0))
        path=e.level_curve(4,80)
        self.assertEqual(len(path),80)
        for x,y in path: self.assertAlmostEqual(e.objective(x,y),4)
