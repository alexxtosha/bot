import asyncio
import logging

from config import BOT_TOKEN
from bot import ChristmasBot
from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from inventory import Inventory

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    if not BOT_TOKEN:
        logger.error("Ошибка: Не найден BOT_TOKEN в файле .env!")
        return

    calculator = GoodnessCalculator()
    distributor = GiftDistributor()
    inventory = Inventory()

    bot = ChristmasBot(
        token=BOT_TOKEN,
        calculator=calculator,
        distributor=distributor,
        inventory=inventory,
    )

    try:
        asyncio.run(bot.run())
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
    except Exception as e:
        logger.exception(f"Критическая ошибка: {e}")


if __name__ == "__main__":
    main()