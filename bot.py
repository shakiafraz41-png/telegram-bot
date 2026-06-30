
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8680342625:AAH5lDNKFlcFQqqLExlzOZ5bclFHLMjquqw"

CHANNEL = "https://t.me/TBH_653"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام 🤍\nاول عضو کانال شو:\n" + CHANNEL +
        "\nبعد لینک Pinterest رو بفرست 📌"
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    await update.message.reply_text("⏳ در حال دریافت لینک...")

    await update.message.reply_text(
        "فعلاً فقط لینک رو گرفتم 👍\n(نسخه ساده فعاله)"
    )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

app.run_polling()
