# گرادیان نزولی با چند نقطهٔ شروع روی هیملبلاو

1. **عنوان و هدف:** مشاهدهٔ اثر چند نقطهٔ شروع بر کمینه‌های محلی.
2. **فصل:** فصل 6 نسخهٔ V19.
3. **مسئله:** Multi-start gradient descent on Himmelblau.
4. **روش و سازگاری اجرایی:** Exposed learning rate, tolerance and cap; records each run’s iterate, objective and gradient norm when CSV reporting is requested.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install numpy.
6. **اجرا:** python chapters/chapter-06/book-examples/himmelblau_multistart/himmelblau_multistart.py --lr 0.001 --max-iter 2000 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-06/book-examples/himmelblau_multistart/run.ipynb).
7. **خروجی مورد انتظار:** The default starting points approach different minima, with a near-zero objective; a larger learning rate may diverge. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** مسیر، مقدار تابع یا خطا و شرایط توقف را مقایسه کنید. جواب فقط برای همین تنظیم آزمایش معتبر است.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
