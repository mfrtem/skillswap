from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Заполнить анкету")],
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