import asyncio
import json
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo

from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from inventory import Inventory


class ChristmasBot:
    def __init__(
        self,
        token: str,
        calculator: GoodnessCalculator,
        distributor: GiftDistributor,
        inventory: Inventory,
        webapp_url: str,  # URL твоего веб-приложения
    ):
        self.bot = Bot(token=token)
        self.dp = Dispatcher()
        self.calculator = calculator
        self.distributor = distributor
        self.inventory = inventory
        self.webapp_url = webapp_url
        self._register_handlers()

    def _register_handlers(self):
        self.dp.message.register(self.cmd_start, Command("start"))
        self.dp.message.register(self.cmd_webapp, Command("play", "game"))
        self.dp.message.register(self.handle_webapp_data)

    async def cmd_start(self, message: types.Message):
        keyboard = types.ReplyKeyboardMarkup(
            keyboard=[
                [types.KeyboardButton(text="🎮 Играть", web_app=WebAppInfo(url=self.webapp_url))]
            ],
            resize_keyboard=True,
        )
        await message.answer(
            "🎄 Привет! Нажми кнопку ниже, чтобы открыть игру:",
            reply_markup=keyboard,
        )

    async def cmd_webapp(self, message: types.Message):
        await message.answer(
            "Открываю игру...",
            reply_markup=types.ReplyKeyboardMarkup(
                keyboard=[
                    [types.KeyboardButton(text="🎮 Играть", web_app=WebAppInfo(url=self.webapp_url))]
                ],
                resize_keyboard=True,
            ),
        )

    async def handle_webapp_data(self, message: types.Message):
        """Принимает данные от Web App."""
        if message.web_app_data:
            try:
                data = json.loads(message.web_app_data.data)
                await message.answer(
                    f"🎁 Твой результат: {data.get('name', 'Неизвестно')}\n"
                    f"📊 {data.get('score', '')}"
                )
            except Exception as e:
                print(f"Ошибка парсинга данных: {e}")

    async def run(self):
        print("🎄 Рождественский бот запущен!")
        await self.dp.start_polling(self.bot)