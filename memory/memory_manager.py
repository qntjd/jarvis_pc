import json
import os

MEMORY_FILE = "memory/user_commands.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def remember_command(alias: str, actions: list):
    data = load_memory()
    data[alias] = actions
    save_memory(data)

def get_memory_command(text: str):
    data = load_memory()
    for key, actions in data.items():
        if key in text:
            return actions
    return None
