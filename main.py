import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Бот успешно запущен!")

async def hug(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.reply_to_message:
        target = update.message.reply_to_message.from_user.first_name
        user = update.message.from_user.first_name
        await update.message.reply_text(f"🤗 {user} обнял(а) {target}!")
    else:
        await update.message.reply_text("Ответь на сообщение пользователя этой командой!")

def main():
    if not TOKEN:
        print("Ошибка: Токен не найден!")
        return

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("hug", hug))

    print("Бот запущен...")
    app.run_polling()

if __name__ == '__main__':
    main()
