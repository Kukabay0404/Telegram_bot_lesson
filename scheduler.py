import datetime
from aiogram import Bot
from database import get_all_deadlines

async def check_deadlines(bot: Bot):
    all_data = get_all_deadlines()
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    
    # Форматируем завтрашнюю дату в строку, как в нашем JSON
    tomorrow_str = tomorrow.strftime("%Y-%m-%d")
    
    for item in all_data:
        # Если дата дедлайна совпадает с завтрашним днем
        if item["date"] == tomorrow_str:
            try:
                await bot.send_message(
                    item["user_id"], 
                    f"⚠️ Напоминание! Завтра дедлайн по предмету: **{item['subject']}**"
                )
            except Exception as e:
                print(f"Не удалось отправить сообщение {item['user_id']}: {e}")

def setup_scheduler(scheduler, bot: Bot):
    # Добавляем задачу: проверять дедлайны каждый день в 09:00
    # Для тестов можно поставить интервал в секундах: seconds=60
    scheduler.add_job(check_deadlines, "cron", hour=9, minute=0, args=[bot])
    # scheduler.add_job(check_deadlines, "interval", seconds=30, args=[bot]) # Вариант для тестов