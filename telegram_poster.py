from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL

bot = Bot(token=TELEGRAM_BOT_TOKEN)


async def send_to_channel(text: str):
    """ارسال پست به کانال"""
    await bot.send_message(
        chat_id=TELEGRAM_CHANNEL,
        text=text,
        parse_mode="HTML",
        disable_web_page_preview=False
    )
