import os
import re
from types import SimpleNamespace

try:
    import config
except ModuleNotFoundError as exc:
    if exc.name != 'config':
        raise
    config = SimpleNamespace()


def require_bot():
    value = os.getenv('BOT_TOKEN') or getattr(config, 'BOT_TOKEN', '')
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]+:[A-Za-z0-9_-]{30,}', value):
        raise SystemExit('Configure BOT_TOKEN before starting the bot.')
    return value


def require_session():
    value = os.getenv('FLASK_SECRET_KEY', '')
    if len(value.strip()) < 32:
        raise SystemExit('Set FLASK_SECRET_KEY to a random value of at least 32 characters.')
    return value
