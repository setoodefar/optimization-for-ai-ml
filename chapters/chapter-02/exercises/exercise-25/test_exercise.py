"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_membership(self):
        import numpy as np
        points=e.make_points()
        self.assertEqual(points.shape,(24,2))
        np.testing.assert_array_equal(points,e.make_points())
        hull=e.hull_of(points)
        self.assertTrue(e.inside_mask(hull,points).all())
        self.assertFalse(e.inside_mask(hull,np.array([[2,2]])).any())
