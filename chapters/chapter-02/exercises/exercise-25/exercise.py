"""تمرین 25، فصل 2 | پوش محدب ۲۴ نقطه"""

import numpy as np


from scipy.spatial import ConvexHull


def make_points(seed=42, count=24):
    """آرایهٔ نمونه‌های (count,2) از مربع واحد."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: make_points")


def hull_of(points):
    """ساختار ConvexHull برای نمونه‌ها."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: hull_of")


def inside_mask(hull, points, tol=1e-10):
    """پرچم داخل بودن نقاط، شامل مرز."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: inside_mask")


def draw(points,hull,path='convex_hull.png'):
    """ذخیرهٔ نمودار نقاط و مرز در فایل PNG."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: draw")


def demo():
    """چاپ نتیجه و رسم شکل."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: demo")


if __name__ == '__main__':
    demo()
