import os
from pathlib import Path

BASE_DIR = Path(__file__).parent
INSTANCE_PATH = BASE_DIR / 'instance'
class Config:
    ARDUINO_IP = "192.168.2.2"  # Замените на реальный IP Arduino
    ARDUINO_URL = f"http://{ARDUINO_IP}"
    SECRET_KEY ='0fbe1eab-252a-4e1d-8d87-8edcc3f1c71f-a3f9e2f5-f451-430d-8fad-0b39ceadee5a'
    ADMIN_PASSWORD ='0fbe1eab-252a-4e1d-8d87-8edcc3f1c71f-a3f9e2f5-f451-430d-8fad-0b39ceadee5a'
    PORT=5000
    DATABASE_PATH = INSTANCE_PATH / 'servers.db'
    SCHEMA_PATH = BASE_DIR / 'schema.sql'
    REGISTRATION_LIMITS = {
        'MAX_REQUESTS_PER_DAY': 200,  # Макс. заявок в сутки
        'MIN_SECONDS_BETWEEN': 60   # секунд между заявками
    }