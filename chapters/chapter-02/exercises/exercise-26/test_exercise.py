"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_coefficients(self):
        import numpy as np
        X,y=e.data()
        for k in ('ols','ridge','lasso'):
            np.testing.assert_allclose(e.fit_orthogonal(X,y,k,0),[3,.4])
        np.testing.assert_allclose(e.fit_orthogonal(X,y,'ridge',.5),[1.5,.2])
        np.testing.assert_allclose(e.fit_orthogonal(X,y,'lasso',.3),[2.4,0])
        w=e.fit_orthogonal(X,y,'lasso',.3)
        self.assertLess(e.objective(X,y,w,'lasso',.3),e.objective(X,y,np.zeros(2),'lasso',.3))
