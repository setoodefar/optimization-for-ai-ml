"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_aggregation(self):
        models=[[.6],[.7],[.5],[.8]]
        self.assertAlmostEqual(e.aggregate(models,[1000,2000,1500,500])[0],.63)
        self.assertAlmostEqual(e.aggregate(models,[1,1,1,1])[0],.65)
        self.assertEqual(e.aggregate([[1,4],[3,0]],[1,1]),[2,2])
        with self.assertRaises(ValueError): e.aggregate([[1],[2,3]],[1,1])
