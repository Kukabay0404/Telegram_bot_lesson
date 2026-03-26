# database.py
import json
import os
from config import DATA_FILE # Не забудьте добавить DATA_FILE = "deadlines.json" в config.py!

def get_all_deadlines():
    if not os.path.exists(DATA_FILE):
        return []
    
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_deadline(user_id, subject, date):
    deadlines = get_all_deadlines()
    
    new_entry = {
        "user_id": user_id,
        "subject": subject,
        "date": date
    }
    
    deadlines.append(new_entry)
    
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(deadlines, f, indent=4, ensure_ascii=False)