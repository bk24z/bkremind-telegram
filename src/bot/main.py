import os
import logging
from telegram import Update
from telegram.ext import (
    filters,
    MessageHandler,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)
from dotenv import load_dotenv

from bot.services.raindrop import raindrop_client
from tldextract import extract

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text="I'm a bot, please talk to me!"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="<b>Command List</b>\n/start - start using the bot\n/help - open help and command list",
        parse_mode="HTML",
    )


async def review_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = "<b>Your Review</b>\n\n"
    for raindrop in raindrop_client.get_latest_raindrops():
        title = raindrop["title"]
        url = raindrop["link"]
        extracted_url = extract(url)
        result += f"<b>{title}</b>\nfrom <a href='{url}'>{extracted_url.domain}.{extracted_url.suffix} →</a>\n\n"
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=result,
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Sorry, I didn't understand that command. Try typing /help.",
    )


if __name__ == "__main__":
    load_dotenv()

    application = ApplicationBuilder().token(os.getenv("TELEGRAM_BOT_TOKEN")).build()

    start_handler = CommandHandler("start", start_command)
    help_handler = CommandHandler("help", help_command)
    review_handler = CommandHandler("review", review_command)
    unknown_handler = MessageHandler(filters.COMMAND, unknown_command)

    application.add_handler(start_handler)
    application.add_handler(help_handler)
    application.add_handler(review_handler)
    application.add_handler(unknown_handler)

    application.run_polling()
