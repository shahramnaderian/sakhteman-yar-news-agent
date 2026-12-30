from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("توکن ربات تنظیم نشده است! فایل .env را چک کنید.")

bot = Bot(token=TELEGRAM_BOT_TOKEN)


async def send_to_channel(text: str):
    """ارسال پست به کانال"""
    await bot.send_message(
        chat_id=TELEGRAM_CHANNEL,
        text=text,
        disable_web_page_preview=False
    )
