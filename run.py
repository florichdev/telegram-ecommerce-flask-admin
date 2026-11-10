import subprocess
import threading

def run_bot():
    subprocess.run(["python", "bot/main.py"])

def run_admin_panel():
    subprocess.run(["python", "admin_panel/app.py"])

if __name__ == '__main__':
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.start()

    run_admin_panel()