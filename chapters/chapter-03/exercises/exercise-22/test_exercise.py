"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_three_rates(self):
        for alpha in (.1,.01,.5):
            path=e.trajectory(alpha=alpha)
            self.assertEqual(len(path),16)
            self.assertEqual(path[0],0)
            self.assertAlmostEqual(path[-1],7-7*(1-2*alpha)**15)
        self.assertEqual(e.trajectory(alpha=.5,steps=1),[0,7])
        self.assertLess(e.objective(e.trajectory(alpha=.1)[-1]),e.objective(e.trajectory(alpha=.01)[-1]))
