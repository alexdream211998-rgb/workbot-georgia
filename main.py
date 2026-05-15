import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("8869344385:AAHSH-ClFylF4tZ8G_atE0xUp0O0B9JErRc")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to WorkBot Georgia 🇬🇪\n"
        "Я помогу тебе найти работу.\n\n"
        "Напиши, что ты ищешь."
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔎 Ищу вакансии... скоро будет AI поиск.")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

app.run_polling()
