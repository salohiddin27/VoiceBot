import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.types import FSInputFile
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from dotenv import load_dotenv
from gtts import gTTS

load_dotenv()
API_TOKEN = os.getenv("API_TOKEN")
MY_USER_ID = os.getenv("MY_USER_ID")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


async def send_morning_greeting():
    voice_text = "Good morning bro! It's 7 AM, time to start your day."
    file_name = "morning.mp3"

    text = gTTS(text=voice_text, lang='en', tld='co.uk')
    text.save(file_name)

    audio = FSInputFile(file_name)
    await bot.send_voice(chat_id=MY_USER_ID, voice=audio, caption="Xayrli tong!")

    if os.path.exists(file_name):
        os.remove(file_name)


async def main():
    scheduler = AsyncIOScheduler(timezone='Asia/Tashkent')

    scheduler.add_job(send_morning_greeting, 'cron', hour=7, minute=00)

    scheduler.start()

    print("Bot ishga tushdi va 07:00 ga rejalashtirildi...")

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot o'chirildi")
