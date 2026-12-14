import os


TOKEN = os.getenv("BOT_TOKEN", "")
DB_URL = os.getenv("DB_URL", "sqlite+aiosqlite:///remind_bot.sqlite3")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is required")

# Внимание! Добавьте config.py в файл .gitignore!
