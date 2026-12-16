import logging
from aiogram import Bot, Dispatcher

from handlers import Handlers
from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from inventory import Inventory

logger = logging.getLogger(__name__)


class ChristmasBot:
    def __init__(
            self,
            token: str,
            calculator: GoodnessCalculator,
            distributor: GiftDistributor,
            inventory: Inventory,
    ):
        self.bot = Bot(token=token)
        self.dp = Dispatcher()

        self.handlers = Handlers(calculator, distributor, inventory)
        self.handlers.register(self.dp)

    async def run(self):
        logger.info("Рождественский бот запущен!")
        await self.dp.start_polling(self.bot)
