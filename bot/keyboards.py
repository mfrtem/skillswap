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