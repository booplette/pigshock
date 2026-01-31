import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from pishockpy import PishockAPI

TELEGRAM_API_KEY = os.getenv("TELEGRAM_API_KEY")
PISHOCK_API_KEY = os.getenv("PISHOCK_API_KEY")
PISHOCK_USERNAME = os.getenv("PISHOCK_USERNAME")
PISHOCK_SHARE_CODE = os.getenv("PISHOCK_SHARE_CODE")
PISHOCK_APP_NAME = os.getenv("PISHOCK_APP_NAME")

print(TELEGRAM_API_KEY, PISHOCK_API_KEY, PISHOCK_USERNAME, PISHOCK_SHARE_CODE, PISHOCK_APP_NAME)

pishock = PishockAPI(PISHOCK_API_KEY, PISHOCK_USERNAME, PISHOCK_SHARE_CODE, PISHOCK_APP_NAME)

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    pishock.beep(1)
    await update.message.reply_text(f'Hello {update.effective_user.first_name}')


app = ApplicationBuilder().token(TELEGRAM_API_KEY).build()

app.add_handler(CommandHandler("hello", hello))

app.run_polling()