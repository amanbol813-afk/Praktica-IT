import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from telegram import Bot


logging.getLogger("httpx").setLevel(logging.WARNING)

TOKEN = "8505200805:AAFK5IVksKjC41Vn0KwYC5xM7McGsRtqIYA"
CHAT_ID = "-1003473270748"
logging.basicConfig(level=logging.INFO)


bot = Bot(token=TOKEN)
bot.send_message(chat_id=CHAT_ID, text="Бот запущен автоматически!")



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Бот запущен!")


async def get_chat_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat.id
    await update.message.reply_text(f"Ваш chat_id: {chat_id}")


def run_bot():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", get_chat_id))

    print("Telegram bot is running...")
    app.run_polling()



if __name__ == "__main__":
    run_bot()
