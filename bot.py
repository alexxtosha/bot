from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from states import UserStates


class ChristmasBot:

    def __init__(self, token: str, calculator: GoodnessCalculator, distributor: GiftDistributor):
        self.bot = Bot(token=token)
        self.dp = Dispatcher()
        self.calculator = calculator
        self.distributor = distributor
        self._register_handlers()

    def _register_handlers(self):
        self.dp.message.register(self.cmd_start, Command("start"))
        self.dp.message.register(self.process_answer, StateFilter(UserStates.waiting_for_answer))

    async def cmd_start(self, message: types.Message, state: FSMContext):
        await message.answer(
            "Привет! Рождество уже близко! \n"
            "Скажи честно, ты был хорошим в этом году? (Напиши 'Да' или 'Нет')"
        )
        await state.set_state(UserStates.waiting_for_answer)

    async def process_answer(self, message: types.Message, state: FSMContext):

        user_text = message.text

        score = self.calculator.calculate(user_text)

        gift_text = self.distributor.get_gift(score)

        await message.answer(gift_text)
        await state.clear()

    async def run(self):
        print("🎄 Рождественский бот запущен!")
        await self.dp.start_polling(self.bot)