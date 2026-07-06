import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
DB_PATH = os.getenv("DB_PATH", str(PROJECT_ROOT / "db.sqlite3"))

if not TOKEN:
    raise RuntimeError(
        "Не найден TELEGRAM_BOT_TOKEN. Создайте .env по примеру env.example."
    )
