from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
import asyncio
class ChristmasBot:
    def __init__(self, token: str, calculator: GoodnessCalculator, distributor: GiftDistributor):
        self.bot = Bot(token=token)
        self.dp = Dispatcher()
        self.calculator = calculator
        self.distributor = distributor
        self._register_handlers()

    def _register_handlers(self):
        self.dp.message.register(self.cmd_start, Command("start"))
        self.dp.callback_query.register(
            self.process_answer,
            lambda c: c.data in ("good", "bad", "retry")
        )

    async def cmd_start(self, message: types.Message):
        await self._send_question(message)

    async def _send_question(self, message: types.Message):
        keyboard = types.InlineKeyboardMarkup(inline_keyboard=[
            [
                types.InlineKeyboardButton(text="Да", callback_data="good"),
                types.InlineKeyboardButton(text="Нет", callback_data="bad"),
            ]
        ])


        try:
            await message.edit_text(
                "🎄 Скажи честно, ты был хорошим в этом году?",
                reply_markup=keyboard,
            )
        except Exception:

            await message.answer(
                "🎄 Скажи честно, ты был хорошим в этом году?",
                reply_markup=keyboard,
            )

    async def process_answer(self, callback_query: types.CallbackQuery):
        if callback_query.data == "retry":
            await callback_query.answer()
            await self._send_question(callback_query.message)
            return

        await callback_query.answer()
        loading_msg = await callback_query.message.answer("🎰 Крутим новогодний барабан... ⏳")


        await asyncio.sleep(2)

        user_answer = "Да" if callback_query.data == "good" else "Нет"
        score = self.calculator.calculate(user_answer)
        gift = self.distributor.get_gift(score)

        caption = f"{gift.name}\n\nТвоя степень хорошевести: *{score}%*"

        retry_keyboard = types.InlineKeyboardMarkup(
            inline_keyboard=[
                [types.InlineKeyboardButton(text="🔄 Попробовать ещё раз", callback_data="retry")],
            ]
        )
        await loading_msg.delete()
        await callback_query.message.answer_photo(
            photo=gift.image_url,
            caption=caption,
            reply_markup=retry_keyboard,
            parse_mode="Markdown",
        )
        await callback_query.answer()



    async def run(self):
        print("🎄 Рождественский бот запущен!")
        await self.dp.start_polling(self.bot)
