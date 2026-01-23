import os
import asyncio
import telegram
from dotenv import load_dotenv, dotenv_values
from telegram import Update


async def main():
    load_dotenv()
    bot = telegram.Bot(os.getenv("TELEGRAM_BOT_TOKEN"))
    async with bot:
        print(await bot.get_me())
        update: Update = (await bot.get_updates())[0]
        print(update)
        my_chat_id = update.message.from_user.id
        print(my_chat_id)
        await bot.send_message(text='Hi!', chat_id=my_chat_id)


if __name__ == '__main__':
    asyncio.run(main())
