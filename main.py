import os
import asyncio
import logging
from dotenv import load_dotenv

from bot import ChristmasBot
from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from inventory import Inventory

logging.basicConfig(level=logging.INFO)


def main():
    load_dotenv()
    bot_token = os.getenv("BOT_TOKEN")

    # ВАЖНО: URL твоего веб-приложения (должен быть HTTPS!)
    webapp_url = os.getenv("WEBAPP_URL", "https://твой-домен.com/webapp/index.html")

    if not bot_token:
        print("Ошибка: Не найден BOT_TOKEN в .env!")
        return

    calculator = GoodnessCalculator()
    distributor = GiftDistributor()
    inventory = Inventory()

    bot = ChristmasBot(
        token=bot_token,
        calculator=calculator,
        distributor=distributor,
        inventory=inventory,
        webapp_url=webapp_url,
    )

    asyncio.run(bot.run())


if __name__ == "__main__":
    main()