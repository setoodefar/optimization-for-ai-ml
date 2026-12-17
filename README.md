# Optimization for AI & Machine Learning

**Companion Code Repository | کدها و منابع تکمیلی کتاب بهینه‌سازی**

This repository contains source code, practical examples, exercises, and supplementary projects accompanying the book *Optimization for AI & Machine Learning* (V19).

<a id="quick-start"></a>

## شروع سریع | Quick start

| مسیر | کار لازم |
|---|---|
| **اجرا در Colab** | [بازکردن اولین دفترچه](https://colab.research.google.com/github/setoodefar/optimization-for-ai-ml/blob/main/quick-start/first-run.ipynb) → Runtime → Run all. ممکن است ورود به حساب گوگل لازم باشد. |
| **اجرا در مرورگر بدون حساب** | [آزمایش تعاملی فصل ۳](https://setoodefar.github.io/optimization-for-ai-ml/)؛ پارامتر را تغییر دهید و «اجرا» را بزنید. |
| **اجرای آفلاین بدون نصب** | [دانلود بستهٔ ثابت V19](https://github.com/setoodefar/optimization-for-ai-ml/archive/refs/tags/v19.0.zip) → استخراج → بازکردن [quick-start/run.html](quick-start/run.html). |
| **اجرای محلی** | python quick-start/gradient_descent.py --lr 0.1 --steps 20 --csv convergence.csv |
| **Jupyter محلی** | python -m pip install -r requirements-notebook.txt و سپس python -m jupyterlab. هر مثال وابستگی‌های خودش را در README دارد. |

**اولین آزمایش، فصل ۳:** پیش‌فرض را اجرا کنید، نرخ یادگیری را تغییر دهید و جدول گام‌ها، نمودار همگرایی گرادیان نزولی و مومنتوم و CSV را مقایسه کنید.

## به‌ترتیب فصل

1. [مبانی و صورت‌بندی ریاضی مسائل بهینه‌سازی](chapters/chapter-01/README.md)
2. [مبانی و ساختار بهینه‌سازی محدب](chapters/chapter-02/README.md)
3. [الگوریتم‌های مبتنی بر گرادیان](chapters/chapter-03/README.md)
4. [روش نیوتن، شبه‌نیوتن و همگرایی](chapters/chapter-04/README.md)
5. [بهینه‌سازی مقید، لاگرانژ و دوگانگی](chapters/chapter-05/README.md)
6. [بهینه‌سازی غیرمحدب و چالش‌ها](chapters/chapter-06/README.md)
7. [توابع زیان، منظم‌سازی و بهینه‌سازی نامشتق‌پذیر](chapters/chapter-07/README.md)
8. [الگوریتم‌های فراابتکاری و هوش ازدحامی](chapters/chapter-08/README.md)
9. [بهینه‌سازی ابرپارامترها در یادگیری ماشین](chapters/chapter-09/README.md)
10. [مباحث پیشرفته در بهینه‌سازی](chapters/chapter-10/README.md)
11. [روندهای نوین و آینده‌پژوهی](chapters/chapter-11/README.md)

پایتون برای پیاده‌سازی اجرایی، Jupyter برای آموزش قدم‌به‌قدم، CSV برای ریز نتایج و Markdown برای راهنما استفاده شده است. جواب‌های تشریحی مدرس [جدا از شاخهٔ عمومی](docs/instructor-access.md) هستند.

**نکته:** امتیاز اعتبارسنجی متقاطع را به‌عنوان نتیجهٔ آزمون مستقل گزارش نکنید. هنگام مقایسه، بذر تصادفی، بودجهٔ اجرا و نقطهٔ شروع را ثابت یا ثبت کنید.

[نمایهٔ تمرین‌ها](docs/exercises.md) · [پروژه‌های نمونه](docs/projects.md) · [پوشش نسخه و مرز مثال‌های کتاب](docs/coverage.md)

[نمایهٔ همهٔ ۲۶۳ تمرین کتاب](docs/exercise-index-v19.md) · [راهنمای اجرای محلی در ویندوز، مک و لینوکس](docs/local-run.md)
