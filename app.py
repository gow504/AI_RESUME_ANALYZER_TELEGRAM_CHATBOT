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

    app.run_polling()


if __name__ == "__main__":
    main()