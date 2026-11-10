"""
Конфигурационный файл для Telegram E-Commerce Store & Admin Panel
ИНСТРУКЦИЯ: Скопируйте этот файл как config.py и заполните своими данными
"""

BOT_TOKEN = 'YOUR_BOT_TOKEN_HERE'
BOT_USERNAME = 'your_bot_username'

ADMIN_IDS = [123456789]

SECRET_KEY = 'your-secret-key-for-flask-sessions'
FLASK_HOST = '0.0.0.0'
FLASK_PORT = 5000
DEBUG = True

DATABASE_PATH = 'shared_database.db'

PAYMENT_TOKEN = 'YOUR_PAYMENT_PROVIDER_TOKEN'
PAYMENT_PROVIDER = 'provider_name'

SHOP_NAME = 'E-Commerce Store'
CURRENCY = 'RUB'
CURRENCY_SYMBOL = '₽'

NOTIFICATION_CHAT_ID = 123456789

LOG_LEVEL = 'INFO'
LOG_FILE = 'shop.log'