"""تمرین 14، فصل 9 | جست‌وجوی شبکه‌ای SVM روی Wine"""

from sklearn.datasets import load_wine


from sklearn.model_selection import GridSearchCV,train_test_split,StratifiedKFold


from sklearn.pipeline import make_pipeline


from sklearn.preprocessing import StandardScaler


from sklearn.svm import SVC


def search(seed=42):
    """بهترین ترکیب، میانگین امتیاز CV، امتیاز آزمون، تعداد ترکیب‌های ارزیابی‌شده."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: search")


def demo():
    """گزارش جداگانهٔ اعتبارسنجی و آزمون."""
    # TODO: این بخش را کامل کنید.
    raise NotImplementedError("TODO: demo")


if __name__ == '__main__':
    demo()
