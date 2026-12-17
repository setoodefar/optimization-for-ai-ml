"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_losses(self):
        self.assertAlmostEqual(e.mse([0,1,-2]),5/3)
        self.assertAlmostEqual(e.mae([0,1,-2]),1)
        self.assertAlmostEqual(e.huber([0,1,-2]),2/3)
        self.assertAlmostEqual(e.huber([2],delta=2),2)
        self.assertAlmostEqual(e.huber([2.00001],delta=2),2.00002)
        self.assertGreater(e.mse([10]),e.huber([10]))
