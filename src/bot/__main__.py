import os
import asyncio
import telegram
from dotenv import load_dotenv, dotenv_values


async def main():
    load_dotenv()
    bot = telegram.Bot(os.getenv("TELEGRAM_BOT_TOKEN"))
    async with bot:
        print(await bot.get_me())


if __name__ == '__main__':
    asyncio.run(main())
