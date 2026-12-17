
import os
import asyncio
from urllib.parse import urlparse

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["step"] = "url"
    await update.message.reply_text(
        "🤖 ANIK AUTO BOT\n\n"
        "Website-এর URL পাঠাও।"
    )

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task = context.user_data.get("task")

    if task and not task.done():
        task.cancel()
        await update.message.reply_text("🛑 কাজ বন্ধ করা হয়েছে।")
    else:
        await update.message.reply_text("এখন কোনো কাজ চলছে না।")

async def receive(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if context.user_data.get("step") != "url":
        await update.message.reply_text("/start লিখে শুরু করো।")
        return

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        await update.message.reply_text("সঠিক Website URL পাঠাও।")
        return

    context.user_data["url"] = url
    context.user_data["step"] = None

    await update.message.reply_text(
        "লিংক গ্রহণ করা হয়েছে!\n"
        "এটি শুধু অনুমোদিত Website-এর পরীক্ষামূলক ব্যবহারের জন্য।"
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive)
    )

    app.run_polling()

if __name__ == "__main__":
    main()
