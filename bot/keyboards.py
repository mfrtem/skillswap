from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Заполнить анкету")],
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