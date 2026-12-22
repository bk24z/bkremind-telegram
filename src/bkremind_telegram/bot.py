import logging
import os

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from bkremind_telegram.services.raindrop import raindrop_client

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="I'm a bot, please talk to me!",
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="<b>Command List</b>\n/start - start using the bot\n/help - open help and command list",
        parse_mode="HTML",
    )


async def review_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [
            InlineKeyboardButton(text="Start", callback_data="review:start"),
            InlineKeyboardButton(text="Snooze", callback_data="review:snooze"),
        ],
    ]
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="<b>Your Review</b>\n☁️ x°C\n📬 x items saved today",
        parse_mode="HTML",
        disable_notification=False,
        reply_markup=InlineKeyboardMarkup(keyboard),
    )
    # for raindrop in raindrop_client.get_latest_raindrops(3):
    #     title = raindrop.get("title")
    #     link = raindrop.get("link")
    #     domain = raindrop.get("domain")
    #     cover = raindrop.get("cover")
    #     keyboard = [[InlineKeyboardButton(text="Open", url=link)]]
    #     if cover is not None:
    #         await context.bot.send_photo(
    #             chat_id=update.effective_chat.id,
    #             photo=cover,
    #         )
    #     await context.bot.send_message(
    #         chat_id=update.effective_chat.id,
    #         text=f"<b>{title}</b>\n<i>from {domain}</i>\n\n",
    #         parse_mode="HTML",
    #         disable_web_page_preview=True,
    #         disable_notification=True,
    #         reply_markup=InlineKeyboardMarkup(keyboard),
    #     )


async def unknown_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Sorry, I didn't understand that command. Try typing /help.",
    )


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    command, action = query.data.split(":")

    if command == "review":
        if action == "start":
            context.user_data["review_queue"] = raindrop_client.get_latest_raindrops(5)
            context.user_data["review_index"] = 0
        if action == "next":
            context.user_data["review_index"] = min(
                len(context.user_data["review_queue"]) - 1,
                context.user_data["review_index"] + 1,
            )
        if action == "previous":
            context.user_data["review_index"] = max(
                0,
                context.user_data["review_index"] - 1,
            )

    # await query.edit_message_text(text=f"Selected option: {query.data}")
    raindrop = context.user_data["review_queue"][context.user_data["review_index"]]
    title = raindrop.get("title")
    link = raindrop.get("link")
    domain = raindrop.get("domain")
    cover = raindrop.get("cover")
    keyboard = [
        [
            InlineKeyboardButton(text="Open", url=link),
            InlineKeyboardButton(text="Next", callback_data="review:next"),
            InlineKeyboardButton(text="Snooze", callback_data="review:previous"),
        ],
    ]
    # if cover is not None:
    #     await context.bot.send_photo(
    #         chat_id=update.effective_chat.id,
    #         photo=cover,
    #     )
    # await context.bot.send_message(
    #     chat_id=update.effective_chat.id,
    #     text=f"<b>{title}</b>\n<i>from {domain}</i>\n\n",
    #     parse_mode="HTML",
    #     disable_web_page_preview=True,
    #     disable_notification=True,
    #     reply_markup=InlineKeyboardMarkup(keyboard),
    # )


def start() -> None:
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


if __name__ == "__main__":
    start()
