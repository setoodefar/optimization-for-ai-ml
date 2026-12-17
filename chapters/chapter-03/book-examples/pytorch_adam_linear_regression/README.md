# آموزش رگرسیون خطی با Adam و PyTorch

1. **عنوان و هدف:** برازش ضریب و عرض از مبدأ از روی دادهٔ مصنوعی.
2. **فصل:** فصل 3 نسخهٔ V19.
3. **مسئله:** Linear regression trained by PyTorch Adam.
4. **روش و سازگاری اجرایی:** Fixed seed, exposed epochs and learning rate, and collected pre-update MSE per epoch plus final post-update MSE. One CPU thread for reproducibility.
5. **پیش‌نیاز:** Python 3.10+ و python -m pip install torch.
6. **اجرا:** python chapters/chapter-03/book-examples/pytorch_adam_linear_regression/pytorch_adam_linear_regression.py --epochs 1000 --trace trace.csv. یا [اجرا در Colab](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/chapters/chapter-03/book-examples/pytorch_adam_linear_regression/run.ipynb).
7. **خروجی مورد انتظار:** Weight near 2, bias near 1 with default 1000 epochs; decreasing training MSE. فایل trace.csv تاریخچه را ذخیره می‌کند.
8. **تحلیل:** مسیر، مقدار تابع یا خطا و شرایط توقف را مقایسه کنید. جواب فقط برای همین تنظیم آزمایش معتبر است.

برای همهٔ پارامترهای قابل تنظیم، --help را بزنید.
