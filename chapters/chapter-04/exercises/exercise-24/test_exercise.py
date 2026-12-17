"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_newton_and_gd(self):
        import numpy as np
        H=np.diag([1.,20.])
        gd,n=e.paths(H,[3.,2.])
        np.testing.assert_allclose(gd[0],n[0])
        np.testing.assert_allclose(n[-1],np.zeros(2),atol=1e-12)
        values=np.einsum('ij,jk,ik->i',gd,H,gd)/2
        self.assertEqual(len(gd),26)
        self.assertTrue(np.all(np.diff(values)<0))
