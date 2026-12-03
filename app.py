import os

from telegram.ext import Application

from config import TELEGRAM_BOT_TOKEN
from bot.handlers import get_handlers


def main():

    app = Application.builder().token(
        TELEGRAM_BOT_TOKEN
    ).build()

    for handler in get_handlers():
        app.add_handler(handler)

    print("Telegram Resume Analyzer is running...")

    # Render deployment
    if os.getenv("RENDER"):

        render_url = os.getenv("RENDER_EXTERNAL_URL")
        webhook_secret = os.getenv("WEBHOOK_SECRET")

        if not render_url or not webhook_secret:
            raise ValueError(
                "Missing Render URL or WEBHOOK_SECRET"
            )

        app.run_webhook(
            listen="0.0.0.0",
            port=int(os.getenv("PORT", "10000")),
            url_path="telegram-webhook",
            webhook_url=f"{render_url}/telegram-webhook",
            secret_token=webhook_secret,
            drop_pending_updates=True
        )

    # Local VS Code execution
    else:
        app.run_polling()


if __name__ == "__main__":
    main()