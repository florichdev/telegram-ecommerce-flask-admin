# Local setup

From the repository root, follow [README](README.md) to create a virtual environment and install dependencies.

- Set BOT_TOKEN in the environment or untracked config.py. Use a separate test bot.
- Set FLASK_SECRET_KEY in the environment. Generate at least 32 random characters without displaying them in PowerShell.

```powershell
$env:FLASK_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Changing the value invalidates earlier sessions. Legacy SECRET_KEY, DEBUG and FLASK_HOST template fields are ignored.

Run `python run.py` for both processes or `python -m admin_panel.app` for the loopback dashboard alone. The panel starts a background availability checker. Use synthetic data. Login requires an existing enabled administrator with a password hash in the shared SQLite database.

Payment features require separate provider configuration, Chromium (`python -m playwright install chromium`) and native ZBar for QR decoding. Avoid real payments during review.

Install pytest and run `python -m pytest tests` for offline checks.
