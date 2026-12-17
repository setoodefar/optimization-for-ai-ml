"""آزمون‌های معیار پذیرش؛ اجرا: python -m unittest -v"""
import unittest
import exercise as e


class ExerciseTest(unittest.TestCase):
    def test_multistart(self):
        histories=e.run_five()
        self.assertEqual(len(histories),5)
        self.assertEqual(len({h[0][:2] for h in histories}),5)
        self.assertGreaterEqual(len({tuple(round(v,2) for v in h[-1][:2]) for h in histories}),3)
        for h in histories:
            self.assertLess(h[-1][2],1e-9)
            self.assertTrue(all(b[2]<=a[2]+1e-12 for a,b in zip(h,h[1:])))
