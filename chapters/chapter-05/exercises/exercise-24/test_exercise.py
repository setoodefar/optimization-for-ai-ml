"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_feasible_paths(self):
        import numpy as np
        np.testing.assert_allclose(e.project([0,0]),[0,0])
        np.testing.assert_allclose(e.project([2,1]),[1,0])
        pg,gd=e.paths()
        self.assertTrue(np.all(pg.sum(axis=1)<=1+1e-12))
        self.assertGreater(gd[-1].sum(),1)
        np.testing.assert_allclose(pg[-1],[1,0],atol=1e-5)
        np.testing.assert_allclose(gd[-1],[2,1],atol=1e-5)
