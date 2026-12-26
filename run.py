import subprocess
import sys

from store_settings import require_bot, require_session


def main():
    require_bot()
    require_session()
    from bot.database import init_db
    init_db().dispose()
    bot = subprocess.Popen([sys.executable, '-m', 'bot.main'])
    try:
        panel = subprocess.Popen([sys.executable, '-m', 'admin_panel.app'])
        try:
            while bot.poll() is None:
                try:
                    return panel.wait(timeout=0.5)
                except subprocess.TimeoutExpired:
                    continue
            return bot.returncode
        finally:
            if panel.poll() is None:
                panel.terminate()
            panel.wait()
    finally:
        if bot.poll() is None:
            bot.terminate()
        bot.wait()


if __name__ == '__main__':
    sys.exit(main())
