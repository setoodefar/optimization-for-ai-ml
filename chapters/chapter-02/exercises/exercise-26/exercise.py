"""تمرین 26، فصل 2 | رگرسیون خطی، ریج و لاسو"""

import numpy as np


def data():
    """دادهٔ مصنوعی آموزشی با ستون‌های متعامد."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: data")


def objective(X,y,w,kind='ols',lam=0.):
    """تابع هدف برای kind در {ols,ridge,lasso}."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: objective")


def fit_orthogonal(X,y,kind='ols',lam=0.):
    """ضرایب بهینه برای X با ستون‌های غیرصفر و متعامد."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: fit_orthogonal")


def demo():
    """جدول آموزشی تغییر ضرایب."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: demo")


if __name__ == '__main__':
    demo()
