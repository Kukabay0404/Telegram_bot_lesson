import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN

from lesson_2.handlers import router

# Включаем логирование, чтобы видеть, если что-то пойдет не так
logging.basicConfig(level=logging.INFO)

async def main():
    # Создаем объекты бота и диспетчера
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Подключаем наши обработчики (handlers)
    dp.include_router(router)

    print("Бот запущен...")
    # Запускаем бесконечный цикл опроса серверов Telegram
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")