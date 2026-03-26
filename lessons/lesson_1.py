# handlers.py
from aiogram import Router, types
from aiogram.filters import Command

# Роутер — это распределитель сообщений
router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    # message.answer — отправить ответ в тот же чат
    await message.answer(f"Привет, {message.from_user.full_name}! Я твой помощник по дедлайнам.")


# bot.py
import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN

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