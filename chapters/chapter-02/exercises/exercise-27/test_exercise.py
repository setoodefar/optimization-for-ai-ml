"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_geometry(self):
        import numpy as np
        a,b=e.make_hessians()
        self.assertEqual([e.condition_number(H) for H in (a,b)],[2,25])
        points=e.level_curve(b)
        np.testing.assert_allclose(np.einsum('ij,jk,ik->i',points,b,points)/2,1.0)
        self.assertAlmostEqual(np.ptp(points[:,0])/np.ptp(points[:,1]),5.)
