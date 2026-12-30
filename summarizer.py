def summarize_news(title: str, url: str, source: str) -> str:
    """
    ساخت پست تلگرامی بدون نیاز به هیچ API خارجی
    (نسخه رایگان و ساده)
    """

    # پاک کردن عنوان از کاراکترهای اضافی
    clean_title = title.strip()

    # ساخت پست با قالب حرفه‌ای
    post = f"""⚡ {clean_title}

📰 منبع: {source}

🔗 لینک خبر:
{url}

#ساختمان #برق_ساختمان #تأسیسات_برقی #ساختمان_هوشمند #مقررات_ملی_ساختمان"""

    return post
