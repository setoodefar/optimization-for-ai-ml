# مقایسهٔ BFGS و L-BFGS-B روی تابع روزنبروک

1. **عنوان و هدف:** مقایسهٔ BFGS و L-BFGS-B بر روی تابع روزن‌بروک.
2. **فصل:** فصل 4 نسخهٔ V19.
3. **مسئله:** BFGS and L-BFGS-B on Rosenbrock.
4. **روش و سازگاری اجرایی:** Added SciPy callbacks, exposed start point and iteration cap, and collected comparable traces; the original function, Jacobian and solver choices are unchanged.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install numpy scipy.
6. **اجرا:** python chapters/chapter-04/book-examples/rosenbrock_quasi_newton/rosenbrock_quasi_newton.py --x0 -1.2 1 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-04/book-examples/rosenbrock_quasi_newton/run.ipynb).
7. **خروجی مورد انتظار:** Both solvers should reach approximately (1, 1) from the default start; objective near zero. Compare trajectories and iteration counts, not fixed counts across SciPy versions. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** مسیر، مقدار تابع یا خطا و شرایط توقف را مقایسه کنید. جواب فقط برای همین تنظیم آزمایش معتبر است.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
