import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
import pytz

from news_fetcher import get_all_news
from summarizer import summarize_news
from telegram_poster import send_to_channel
from database import NewsDatabase
from config import POST_TIMES

db = NewsDatabase()
tehran = pytz.timezone("Asia/Tehran")


async def process_and_post():
    print(f"[{datetime.now(tehran)}] شروع جستجوی اخبار...")

    news_list = await get_all_news()
    posted_count = 0

    for news in news_list:
        if db.is_posted(news["url"]):
            continue

        try:
            post_text = await summarize_news(
                title=news["title"],
                url=news["url"],
                source=news["source"]
            )

            await send_to_channel(post_text)
            db.mark_as_posted(news["title"], news["url"])

            print(f"✅ پست ارسال شد: {news['title'][:50]}...")
            posted_count += 1

            # فقط یک پست در هر اجرا (چون ۳ بار در روز اجرا می‌شود)
            break

        except Exception as e:
            print(f"❌ خطا در پردازش خبر: {e}")
            continue

    print(f"تعداد پست ارسال‌شده در این نوبت: {posted_count}")


async def main():
    scheduler = AsyncIOScheduler(timezone=tehran)

    for time_str in POST_TIMES:
        hour, minute = map(int, time_str.split(":"))
        scheduler.add_job(
            process_and_post,
            CronTrigger(hour=hour, minute=minute, timezone=tehran)
        )

    print("ایجنت SakhtemanYarNews شروع به کار کرد...")
    print(f"زمان‌های ارسال: {', '.join(POST_TIMES)}")

    scheduler.start()

    # برای تست فوری می‌تونی این خط رو آنکامنت کنی:
    # await process_and_post()

    # نگه داشتن برنامه
    while True:
        await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
