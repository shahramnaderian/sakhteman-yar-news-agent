from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


async def summarize_news(title: str, url: str, source: str) -> str:
    """خلاصه‌سازی خبر به فارسی با عنوان جذاب"""

    prompt = f"""
تو یک نویسنده حرفه‌ای کانال تلگرام در حوزه ساختمان و تأسیسات برقی هستی.

خبر زیر را به صورت یک پست تلگرامی حرفه‌ای و جذاب به زبان فارسی بنویس:

عنوان اصلی: {title}
منبع: {source}
لینک: {url}

قوانین:
- عنوان جذاب و کوتاه بنویس (با ایموجی مناسب)
- خلاصه خبر در ۳ تا ۵ خط
- لحن حرفه‌ای و مفید
- در انتها منبع و لینک را ذکر کن
- از هشتگ‌های مرتبط استفاده کن (#ساختمان #برق_ساختمان #تأسیسات)

فقط متن پست را بنویس، هیچ توضیح اضافه‌ای نده.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=500
    )

    return response.choices[0].message.content.strip()
