"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_pso(self):
        self.assertEqual(e.objective([0,0]),0)
        self.assertAlmostEqual(e.objective([1,1]),2)
        point,h=e.pso()
        self.assertEqual((point,h),e.pso())
        self.assertTrue(all(abs(v)<=5.12 for v in point))
        self.assertTrue(all(y<=x for x,y in zip(h,h[1:])))
        self.assertAlmostEqual(h[-1],e.objective(point))
        self.assertLess(h[-1],.2)
