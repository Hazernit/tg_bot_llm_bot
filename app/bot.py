# app/bot.py
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
# from app.handlers import register_handlers
from app.handlers import router
import asyncio

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("Бот запускается...")


load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

# регистрируем хендлеры через функцию из handlers.py
# register_handlers(dp)

# Регистрируем роутер с хендлерами
dp.include_router(router)

async def main():
    try:
        print("Бот запускается...")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())


# from dotenv import load_dotenv
# import os
#
# load_dotenv()
# TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
#
# # Проверка
# if TELEGRAM_TOKEN:
#     print("Токен загружен успешно!")
# else:
#     print("Токен не найден. Проверь .env файл.")

