# سامانه مدیریت بلاگ پیشرفته

یک سیستم مدیریت بلاگ حرفه‌ای با Django، مناسب برای رزومه و نمایش مهارت‌های توسعه وب.

## قابلیت‌ها

- ثبت‌نام، ورود و مدیریت پروفایل کاربران
- ایجاد، ویرایش و حذف پست‌ها با پشتیبانی از تصاویر و ویرایشگر Rich Text
- دسته‌بندی‌ها و برچسب‌ها
- سیستم نظرات با امکان تأیید توسط ادمین
- جستجو و صفحه‌بندی
- رابط کاربری واکنش‌گرا با Bootstrap 5

## تکنولوژی‌ها

- **Backend:** Django 5.0+, Python 3.9+
- **Frontend:** Django Templates, Bootstrap 5
- **Database:** SQLite (توسعه)، PostgreSQL (تولید)
- **Packages:** django-ckeditor, pillow

## راه‌اندازی

1. مخزن را کلون کنید: `git clone <repo-url>`
2. محیط مجازی بسازید: `python -m venv venv`
3. فعال‌سازی: `source venv/bin/activate` (Linux/macOS) یا `venv\Scripts\activate` (Windows)
4. نصب وابستگی‌ها: `pip install -r requirements.txt`
5. مهاجرت دیتابیس: `python manage.py migrate`
6. ایجاد superuser: `python manage.py createsuperuser`
7. اجرا: `python manage.py runserver`

## استقرار

برای استقرار روی Heroku:

- `Procfile`: `web: gunicorn blog_project.wsgi`
- `runtime.txt`: `python-3.12.3`
- تنظیم `ALLOWED_HOSTS` و دیتابیس PostgreSQL

## دمو

\[لینک دمو به‌زودیج\]