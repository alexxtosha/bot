import asyncio
import logging
from aiogram import types
from aiogram.filters import Command

from texts import Texts
from keyboards import Keyboards
from calculator import GoodnessCalculator
from gift_distributor import GiftDistributor
from inventory import Inventory

logger = logging.getLogger(__name__)


class Handlers:
    def __init__(
            self,
            calculator: GoodnessCalculator,
            distributor: GiftDistributor,
            inventory: Inventory,
    ):
        self.calculator = calculator
        self.distributor = distributor
        self.inventory = inventory

    async def cmd_start(self, message: types.Message):
        keyboard = Keyboards.yes_no()

        try:
            await message.edit_text(Texts.START_QUESTION, reply_markup=keyboard)
        except Exception:
            await message.answer(Texts.START_QUESTION, reply_markup=keyboard)

    async def cmd_inventory(self, message: types.Message):
        user_id = message.from_user.id
        gifts = self.inventory.get_user_inventory(user_id)
        stats = self.inventory.get_stats(user_id)

        if not gifts:
            await message.answer(Texts.INVENTORY_EMPTY)
            return

        text = Texts.INVENTORY_HEADER
        text += Texts.INVENTORY_STATS_HEADER
        text += Texts.INVENTORY_STATS_TOTAL.format(total=stats['total'])
        text += Texts.INVENTORY_STATS_UNIQUE.format(unique=stats['unique_gifts'])
        text += Texts.INVENTORY_STATS_AVG.format(avg=stats['avg_score'])
        text += Texts.INVENTORY_STATS_BEST.format(best=stats['best_score'])
        text += Texts.INVENTORY_GIFTS_HEADER

        for gift in gifts[-10:][::-1]:
            text += Texts.INVENTORY_GIFT_FORMAT.format(
                name=gift['name'],
                score=gift['score'],
                date=gift['date']
            )

        keyboard = Keyboards.inventory_actions()
        await message.answer(text, parse_mode="HTML", reply_markup=keyboard)

    async def process_callback(self, callback_query: types.CallbackQuery):
        data = callback_query.data
        logger.debug(f"Callback: {data} от {callback_query.from_user.id}")

        if data == "show_inv":
            await callback_query.answer()
            await self.cmd_inventory(callback_query.message)
            return

        if data == "clear_inv":
            keyboard = Keyboards.confirm_clear()
            await callback_query.message.answer(Texts.CONFIRM_CLEAR, reply_markup=keyboard)
            await callback_query.answer()
            return

        if data == "confirm_clear":
            self.inventory.clear_user_inventory(callback_query.from_user.id)
            await callback_query.message.answer(Texts.CLEARED)
            await callback_query.answer()
            return

        if data == "cancel_clear":
            await callback_query.message.answer(Texts.CANCELLED)
            await callback_query.answer()
            return

        if data == "retry":
            await callback_query.answer()
            await self.cmd_start(callback_query.message)
            return

        await callback_query.answer()
        loading_msg = await callback_query.message.answer(Texts.LOADING)

        await asyncio.sleep(2)

        user_answer = "Да" if data == "good" else "Нет"
        score = self.calculator.calculate(user_answer)
        gift = self.distributor.get_gift(score)

        self.inventory.add_gift(
            user_id=callback_query.from_user.id,
            score=score,
            gift_name=gift.name,
            image_url=gift.image_url,
        )

        caption = f"{gift.name}\n\nТвоя степень хорошевести: *{score}%*"
        keyboard = Keyboards.retry_and_inventory()

        await loading_msg.delete()

        try:
            await callback_query.message.answer_photo(
                photo=gift.image_url,
                caption=caption,
                reply_markup=keyboard,
                parse_mode="Markdown",
            )
        except Exception as e:
            logger.error(f"Ошибка отправки фото: {e}")
            await callback_query.message.answer(
                f"{caption}\n\n{Texts.PHOTO_ERROR}",
                reply_markup=keyboard,
                parse_mode="Markdown",
            )

    def register(self, dp):
        dp.message.register(self.cmd_start, Command("start"))
        dp.message.register(self.cmd_inventory, Command("inventory", "inv"))
        dp.callback_query.register(
            self.process_callback,
            lambda c: c.data in (
                "good", "bad", "retry",
                "clear_inv", "confirm_clear", "cancel_clear",
                "show_inv"
            ),
        )