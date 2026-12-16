class Texts:
    START_QUESTION = "Скажи честно, ты был хорошим в этом году?"
    LOADING = "Крутим новогодний барабан..."

    INVENTORY_EMPTY = (
        "Твой инвентарь пуст!\n\n"
        "Нажми /start и попробуй получить свой первый подарок!"
    )

    INVENTORY_HEADER = "<b>Твой инвентарь</b>\n\n"
    INVENTORY_STATS_HEADER = "<b>Статистика:</b>\n"
    INVENTORY_STATS_TOTAL = "• Всего подарков: {total}\n"
    INVENTORY_STATS_UNIQUE = "• Уникальных подарков: {unique}\n"
    INVENTORY_STATS_AVG = "• Средний процент: {avg}%\n"
    INVENTORY_STATS_BEST = "• Лучший результат: {best}%\n\n"
    INVENTORY_GIFTS_HEADER = "<b>Последние 10 подарков:</b>\n\n"
    INVENTORY_GIFT_FORMAT = "<b>{name}</b>\n  {score}% | {date}\n\n"

    CONFIRM_CLEAR = "Ты уверен, что хочешь очистить весь инвентарь?"
    CLEARED = "Инвентарь очищен!"
    CANCELLED = "Отмена. Инвентарь сохранён."

    PHOTO_ERROR = "(Картинка не загрузилась, но подарок твой!)"