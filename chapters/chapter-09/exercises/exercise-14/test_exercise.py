"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_wine_search(self):
        params,cv,test,n=e.search()
        self.assertEqual(n,9)
        self.assertIn(params['svc__C'],[.1,1.,10.])
        self.assertIn(params['svc__gamma'],[.001,.01,.1])
        self.assertTrue(.85<cv<=1 and .85<test<=1)
        self.assertEqual((params,cv,test,n),e.search())
