import json
import os
from config import DATA_FILE

def get_all_deadlines():
    # Проверяем, существует ли файл, чтобы не поймать ошибку
    if not os.path.exists(DATA_FILE):
        return []
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_deadline(user_id, subject, date):
    deadlines = get_all_deadlines()
    
    # Создаем новый "дедлайн" в виде словаря
    new_entry = {
        "user_id": user_id,
        "subject": subject,
        "date": date  # Будем хранить дату в формате "ГГГГ-ММ-ДД"
    }
    
    deadlines.append(new_entry)
    
    # Сохраняем обновленный список обратно в файл
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(deadlines, f, indent=4, ensure_ascii=False)