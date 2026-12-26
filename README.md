# Telegram Storefront

A Telegram store with a product catalog, shopping cart, order management and a Flask administration panel.

Customers browse products by category, change quantities in the cart and track orders in Telegram. Administrators manage products, review orders and update their status in the web dashboard.

> **Local development only.** The development server binds to loopback with debugging disabled. Use an isolated environment with no inbound network access. Do not expose the dashboard publicly or use real customer data.

## Demo

![Administration dashboard with fictional data](docs/demo/dashboard.png)

The dashboard uses the project's HTML template with synthetic counts. The menu below is a layout mockup based on the bot's Russian button labels, not a live Telegram session.

![Bot menu mockup](docs/demo/menu.png)

## Order workflow

```mermaid
flowchart LR
    Catalog --> Cart --> Checkout --> Order
    Order --> Dashboard[Flask admin panel]
    Dashboard --> Status[Updated order status]
    Status --> History[Customer order history]
```

## Checkout and reporting

The bot supports QR payment confirmation and cancels unpaid orders on timeout. The dashboard includes product sales summaries and customer purchase history.

## Components

- **Telegram bot** - Python and python-telegram-bot for shopping and order tracking.
- **Administration** - Flask for product images, inventory, order status and sales summaries.
- **Storage** - SQLite and SQLAlchemy for persistent records.

## Quick start

Use Python 3.10 or newer. From the repository root, prepare a virtual environment and a local configuration.

```bash
python -m venv venv
# Windows PowerShell: venv\Scripts\Activate.ps1
# Linux or macOS: source venv/bin/activate
python -m pip install -r requirements.txt
```

If config.py does not exist, copy `config.example.py` to `config.py`. Set FLASK_SECRET_KEY in the environment and configure a dedicated test bot and administrator account locally. See [setup instructions](SETUP.md). Starting the application connects to Telegram.

```bash
python run.py
```

Open http://localhost:5000 inside the isolated environment.

## Manual walkthrough

1. Add a fictional product called "Sample notebook" in the dashboard.
2. Find it in Telegram, add two units and remove one.
3. Create a test order using fictional details. Avoid real payments.
4. Compare the quantity in the dashboard with the cart.
5. Update the order status and check the customer order history.

## License

[MIT](LICENSE)
