# تنظیم ابرپارامترهای SVC با TPE در Optuna

1. **عنوان و هدف:** استفاده از تاریخچهٔ آزمایش‌ها برای پیشنهاد تنظیم بعدی.
2. **فصل:** فصل 9 نسخهٔ V19.
3. **مسئله:** Optuna TPE hyperparameter search for a Wine SVC.
4. **روش و سازگاری اجرایی:** Joined code snippets split by prose. Changed worker count to one and exposed folds and trial budget. Optional Plotly charts under --plot; optimization history is also exported as CSV.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install optuna scikit-learn pandas.
6. **اجرا:** python chapters/chapter-09/book-examples/wine_optuna_tpe/wine_optuna_tpe.py --cv 3 --trials 12 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-09/book-examples/wine_optuna_tpe/run.ipynb).
7. **خروجی مورد انتظار:** Reports the best successful trial and running best mean CV accuracy. The --plot option requires Plotly and a browser/notebook renderer. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** امتیازهای اعتبارسنجی، نتیجهٔ آزمون مستقل نیستند؛ بودجه و شرایط مقایسه را گزارش کنید.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
