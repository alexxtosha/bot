from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


class Keyboards:
    @staticmethod
    def yes_no() -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Да", callback_data="good"),
                    InlineKeyboardButton(text="Нет", callback_data="bad"),
                ]
            ]
        )

    @staticmethod
    def retry_and_inventory() -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Попробовать ещё раз", callback_data="retry"),
                    InlineKeyboardButton(text="Инвентарь", callback_data="show_inv"),
                ]
            ]
        )

    @staticmethod
    def inventory_actions() -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Крутить ещё", callback_data="retry"),
                    InlineKeyboardButton(text="Очистить", callback_data="clear_inv"),
                ]
            ]
        )

    @staticmethod
    def confirm_clear() -> InlineKeyboardMarkup:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="Да, очистить", callback_data="confirm_clear"),
                    InlineKeyboardButton(text="Отмена", callback_data="cancel_clear"),
                ]
            ]
        )