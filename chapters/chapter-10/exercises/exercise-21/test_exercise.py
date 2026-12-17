"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_expectation(self):
        import numpy as np
        xs=[0,1,2,3,4]
        exact=e.theoretical(xs)
        np.testing.assert_allclose(exact,[6.25,3.25,2.25,3.25,6.25])
        estimate=e.empirical(xs)
        np.testing.assert_allclose(estimate,exact,atol=.06)
        self.assertEqual(int(estimate.argmin()),2)
