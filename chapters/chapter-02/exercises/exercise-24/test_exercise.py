"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_positive_definite(self):
        import numpy as np
        np.testing.assert_allclose(e.hessian(),[[2,2],[2,4]])
        vals, positive=e.analyze()
        np.testing.assert_allclose(vals,[3-np.sqrt(5),3+np.sqrt(5)])
        self.assertTrue(positive)
        self.assertEqual(e.objective([1,2]),13)
