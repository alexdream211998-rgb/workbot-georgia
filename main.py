import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("8869344385:AAEgb1egtM43rkZ2dIPsRkUQJX0DZA3G4Fk")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to WorkBot Georgia 🇬🇪\n"
        "Я помогу тебе найти работу.\n\n"
        "Напиши, что ты ищешь."
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔎 Ищу вакансии... скоро будет AI поиск.")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

    app.run_polling()

if __name__ == "__main__":
    main()
