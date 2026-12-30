# SakhtemanYar News Agent

ایجنت خودکار برای انتشار اخبار حوزه برق ساختمان و صنعت ساختمان‌سازی در کانال تلگرام [@SakhtemanYarNews](https://t.me/SakhtemanYarNews)

## ویژگی‌ها

- جستجوی روزانه اخبار فارسی و بین‌المللی
- ساخت پست‌های تمیز و حرفه‌ای (نسخه رایگان بدون نیاز به API پولی)
- جلوگیری از انتشار اخبار تکراری
- ارسال خودکار ۳ پست در روز (۹ صبح، ۲ ظهر، ۷ عصر به وقت تهران)
- موضوعات: مقررات ملی ساختمان، تأسیسات برقی، ایمنی الکتریکی، ساختمان هوشمند، انرژی خورشیدی و ...

## نصب و راه‌اندازی

### ۱. کلون کردن پروژه
```bash
git clone https://github.com/shahramnaderian/sakhteman-yar-news-agent.git
cd sakhteman-yar-news-agent
```

### ۲. نصب وابستگی‌ها
```bash
pip install -r requirements.txt
```

### ۳. تنظیم فایل محیطی
فایل `.env.example` را کپی کنید و به `.env` تغییر نام دهید:
```bash
cp .env.example .env
```
سپس فقط این مقدار را پر کنید:
- `TELEGRAM_BOT_TOKEN`: توکن ربات از @BotFather

### ۴. اجرا
```bash
python main.py
```

## ساختار پروژه

```
sakhteman-yar-news-agent/
├── config.py
├── database.py
├── news_fetcher.py
├── summarizer.py
├── telegram_poster.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## نکات مهم

- ربات باید ادمین کانال باشد و دسترسی Post Messages داشته باشد.
- برای اجرای دائمی روی سرور از `systemd` یا `screen`/`tmux` استفاده کنید.
- دیتابیس SQLite به صورت خودکار ساخته می‌شود تا از تکرار جلوگیری کند.
- این نسخه کاملاً رایگان است و به هیچ API پولی نیاز ندارد.
