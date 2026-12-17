# اجرای محلی

۱. بسته ZIP را استخراج کنید. اگر فقط آزمایش مرورگری را می‌خواهید، فایل quick-start/run.html را باز کنید؛ اینترنت، Python و حساب کاربری لازم نیست.

۲. برای اجرای محلی Python 3.10+ نصب باشد. ترمینال را در ریشهٔ مخزن باز کنید:

~~~sh
python quick-start/gradient_descent.py --steps 20 --lr 0.1 --csv convergence.csv
~~~

۳. اگر فقط یک برنامهٔ دیگر لازم دارید، وابستگی‌های همان برنامه را از README پوشهٔ خودش نصب کنید. برای هر پروژه می‌توانید محیط مجازی جدا بسازید؛ فعال‌کردن محیط الزامی نیست:

ویندوز:

~~~powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
.venv\Scripts\python.exe -m jupyterlab
~~~

مک و لینوکس:

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-notebook.txt
.venv/bin/python -m jupyterlab
~~~

۴. دفترچهٔ موردنظر را باز و همهٔ سلول‌ها را به‌ترتیب اجرا کنید. فایل trace.csv یا convergence.csv دادهٔ آزمایش است. آن را کنار تنظیم‌ها نگه دارید تا نتیجه قابل بازتولید باشد. برای هر برنامه، گزینهٔ --help را هم می‌توانید ببینید.

## دسترسی آنلاین
پیوند Colab پس از در دسترس بودن مخزن عمومی کار می‌کند. سرویس Colab ممکن است حساب گوگل بخواهد. اگر مسیر آنلاین در دسترس نیست، همین ZIP و اجرای محلی مستقل از Colab هستند.
