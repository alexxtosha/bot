import asyncio

from bot import ChristmasBot
from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from dotenv import load_dotenv
import os
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
async def main():
    calculator = GoodnessCalculator()
    distributor = GiftDistributor()


    bot = ChristmasBot(
        token=BOT_TOKEN,
        calculator=calculator,
        distributor=distributor
    )

    await bot.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен.")