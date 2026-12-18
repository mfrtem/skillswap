from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Заполнить анкету")],
        [KeyboardButton(text="Моя анкета")],
        [KeyboardButton(text="Найти напарника")],
        [KeyboardButton(text="Помощь")],
    ],
    resize_keyboard=True,
)


registration_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Отменить заполнение")]
    ],
    resize_keyboard=True,
)

sex_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Мужчина"),
            KeyboardButton(text="Женщина"),
        ],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)

preferred_sex_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Мужчина"),
            KeyboardButton(text="Женщина"),
            KeyboardButton(text="Любой"),
        ],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)

gap_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Не важно")],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)

format_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Онлайн"),
            KeyboardButton(text="Очно"),
        ],
        [KeyboardButton(text="Любой формат")],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)

skill_rank_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="1"),
            KeyboardButton(text="2"),
            KeyboardButton(text="3"),
        ],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)


skill_more_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Добавить еще")],
        [KeyboardButton(text="Готово")],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)


skill_suggestion_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Да, это он"),
            KeyboardButton(text="Ввести заново"),
        ],
        [KeyboardButton(text="Отменить заполнение")],
    ],
    resize_keyboard=True,
)


def swipe_menu(candidate_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="❤️ Лайк",
                    callback_data=f"swipe:like:{candidate_id}",
                ),
                InlineKeyboardButton(
                    text="👎 Пропустить",
                    callback_data=f"swipe:skip:{candidate_id}",
                ),
            ],
        ],
    )


def incoming_like_menu(liker_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="❤️ Лайкнуть в ответ",
                    callback_data=f"incoming:like:{liker_id}",
                ),
                InlineKeyboardButton(
                    text="👎 Пропустить",
                    callback_data=f"incoming:skip:{liker_id}",
                ),
            ],
        ],
    )