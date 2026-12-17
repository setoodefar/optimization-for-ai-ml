# کمینه‌سازی تابع نمایی با روش نیوتن

1. **عنوان و هدف:** رسیدن به کمینهٔ یک تابع نمایی و مقایسه با جواب تحلیلی.
2. **فصل:** فصل 4 نسخهٔ V19.
3. **مسئله:** Newton minimization of an exponential objective.
4. **روش و سازگاری اجرایی:** Exposed initial point and stopping controls; CSV records the iterate, objective, and gradient residual.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install numpy.
6. **اجرا:** python chapters/chapter-04/book-examples/newton_exponential/newton_exponential.py --x0 0 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-04/book-examples/newton_exponential/run.ipynb).
7. **خروجی مورد انتظار:** x converges to log(3) ≈ 1.09861229 from the default start. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** مسیر، مقدار تابع یا خطا و شرایط توقف را مقایسه کنید. جواب فقط برای همین تنظیم آزمایش معتبر است.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
