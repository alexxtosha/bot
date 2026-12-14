import os
import logging
from dotenv import load_dotenv

from bot import ChristmasBot
from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor

logging.basicConfig(level=logging.INFO)


def main():
    load_dotenv()
    bot_token = os.getenv("BOT_TOKEN")

    if not bot_token:
        logging.error("Ошибка: Не найден BOT_TOKEN в файле .env!")
        return

    calculator = GoodnessCalculator()
    distributor = GiftDistributor()

    bot = ChristmasBot(
        token=bot_token,
        calculator=calculator,
        distributor=distributor,
    )

    import asyncio
    asyncio.run(bot.run())


if __name__ == "__main__":
    main()