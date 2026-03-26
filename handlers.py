from aiogram import Router, types
from aiogram.filters import Command
from database import save_deadline, get_all_deadlines

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я помогу не забыть о дедлайнах.\n\n"
        "**Команды:**\n"
        "/add Предмет ГГГГ-ММ-ДД — добавить дедлайн\n"
        "/list — показать мои дедлайны"
    )

@router.message(Command("add"))
async def cmd_add(message: types.Message):
    # Разбиваем сообщение на части: /add, Предмет, Дата
    args = message.text.split(maxsplit=2)
    
    if len(args) < 3:
        await message.answer("Ошибка! Используй формат: `/add Предмет ГГГГ-ММ-ДД`")
        return

    subject = args[1]
    date_str = args[2]
    
    save_deadline(message.from_user.id, subject, date_str)
    await message.answer(f"✅ Записал: {subject} на {date_str}")

@router.message(Command("list"))
async def cmd_list(message: types.Message):
    all_data = get_all_deadlines()
    # Фильтруем дедлайны только для текущего пользователя
    user_deadlines = [d for d in all_data if d["user_id"] == message.from_user.id]
    
    if not user_deadlines:
        await message.answer("У тебя пока нет записанных дедлайнов. Отдыхай! 😎")
        return

    text = "📅 **Твои дедлайны:**\n\n"
    for item in user_deadlines:
        text += f"• {item['subject']} — {item['date']}\n"
    
    await message.answer(text)