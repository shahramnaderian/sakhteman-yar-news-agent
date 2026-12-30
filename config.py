import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHANNEL = os.getenv("TELEGRAM_CHANNEL", "@SakhtemanYarNews")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# موضوعات جستجو
SEARCH_QUERIES = [
    "مقررات ملی ساختمان مبحث ۱۳",
    "تأسیسات برقی ساختمان",
    "ایمنی الکتریکی ساختمان",
    "ساختمان هوشمند ایران",
    "انرژی خورشیدی ساختمان",
    "استانداردهای برق ساختمان",
    "building electrical regulations",
    "smart building technology",
    "electrical safety construction",
    "solar energy building"
]

# زمان‌های ارسال (به وقت تهران)
POST_TIMES = ["09:00", "14:00", "19:00"]
