# مقایسهٔ جست‌وجوی شبکه‌ای و تصادفی با خط لولهٔ مشترک

1. **عنوان و هدف:** مقایسهٔ شبکه‌ای و تصادفی با تقسیم‌های اعتبارسنجی یکسان.
2. **فصل:** فصل 9 نسخهٔ V19.
3. **مسئله:** Grid versus randomized search under a shared Wine SVC pipeline.
4. **روش و سازگاری اجرایی:** Combined the book’s repeated grid and randomized project fragments into one script with shared CV splits; retained the comparison’s separate 25-trial default and report unequal candidate counts explicitly.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install scipy scikit-learn.
6. **اجرا:** python chapters/chapter-09/book-examples/wine_search_comparison/wine_search_comparison.py --cv 3 --trials 12 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-09/book-examples/wine_search_comparison/run.ipynb).
7. **خروجی مورد انتظار:** Both methods print scores and configuration; CSV reports the exact per-method evaluation budget. Compare budgets as well as mean CV accuracy. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** امتیازهای اعتبارسنجی، نتیجهٔ آزمون مستقل نیستند؛ بودجه و شرایط مقایسه را گزارش کنید.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
