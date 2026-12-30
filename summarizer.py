def summarize_news(title: str, url: str, source: str) -> str:
    """
    ساخت پست تلگرامی بدون نیاز به هیچ API خارجی
    (نسخه رایگان و ساده)
    """

    clean_title = title.strip()

    post = f"""⚡ {clean_title}

📰 منبع: {source}

🔗 لینک خبر:
{url}

━━━━━━━━━━━━━━
#ساختمان #برق_ساختمان #تأسیسات_برقی #ساختمان_هوشمند #مقررات_ملی_ساختمان"""

    return post
