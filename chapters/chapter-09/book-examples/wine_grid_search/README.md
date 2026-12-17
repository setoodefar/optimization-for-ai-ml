# جست‌وجوی شبکه‌ای شرطی برای SVC روی دادهٔ Wine

1. **عنوان و هدف:** جست‌وجوی تنظیم‌های شبکه‌ای شرطی برای SVC.
2. **فصل:** فصل 9 نسخهٔ V19.
3. **مسئله:** Conditional grid search for a Wine SVC.
4. **روش و سازگاری اجرایی:** Kept the original conditional search space and scaling pipeline; changed worker count to one, exposed folds and logged candidate and running-best mean CV accuracy.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install scikit-learn.
6. **اجرا:** python chapters/chapter-09/book-examples/wine_grid_search/wine_grid_search.py --cv 3 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-09/book-examples/wine_grid_search/run.ipynb).
7. **خروجی مورد انتظار:** Returns best conditional SVC configuration and five-fold mean accuracy for the built-in Wine dataset; this is CV, not held-out test performance. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** امتیازهای اعتبارسنجی، نتیجهٔ آزمون مستقل نیستند؛ بودجه و شرایط مقایسه را گزارش کنید.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
