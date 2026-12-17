# جست‌وجوی تصادفی ابرپارامترهای SVC روی دادهٔ Wine

1. **عنوان و هدف:** جست‌وجوی تنظیم‌های SVC با بودجهٔ محدود نمونه‌برداری.
2. **فصل:** فصل 9 نسخهٔ V19.
3. **مسئله:** Randomized hyperparameter search for a Wine SVC.
4. **روش و سازگاری اجرایی:** Kept log-uniform sampling and fixed seed; changed worker count to one and exposed folds and trial budget. CSV distinguishes candidate performance from running best.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install scipy scikit-learn.
6. **اجرا:** python chapters/chapter-09/book-examples/wine_randomized_search/wine_randomized_search.py --cv 3 --trials 12 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-09/book-examples/wine_randomized_search/run.ipynb).
7. **خروجی مورد انتظار:** Prints the best sampled configuration and five-fold mean accuracy; scores are conditional on seed, budget and setup. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** امتیازهای اعتبارسنجی، نتیجهٔ آزمون مستقل نیستند؛ بودجه و شرایط مقایسه را گزارش کنید.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
