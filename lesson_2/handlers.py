# Добавьте эти импорты в handlers.py
from aiogram import Router, types
from aiogram.filters import Command

from lesson_2.databases_1 import save_deadline, get_all_deadlines

router = Router()


@router.message(Command("add"))
async def cmd_add(message: types.Message):
    # message.text это строка вида: /add Математика 2026-05-20
    args = message.text.split()
    
    if len(args) < 3:
        await message.answer("⚠️ Ошибка! Пиши так: `/add Предмет ГГГГ-ММ-ДД`")
        return

    subject = args[1]
    date = args[2]
    
    save_deadline(message.from_user.id, subject, date)
    await message.answer(f"✅ Дедлайн по предмету **{subject}** на {date} успешно записан!")


@router.message(Command("list"))
async def cmd_list(message: types.Message):
    all_data = get_all_deadlines()
    user_id = message.from_user.id
    
    # Оставляем только те записи, где user_id совпадает
    my_deadlines = [d for d in all_data if d["user_id"] == user_id]
    
    if not my_deadlines:
        await message.answer("У тебя пока нет активных дедлайнов. Спи спокойно! 😴")
        return

    response = "📅 **Твой список дедлайнов:**\n\n"
    for item in my_deadlines:
        response += f"• {item['subject']} — {item['date']}\n"
    
    await message.answer(response)