from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.states import RegistrationStates
from bot.keyboards import (
    main_menu,
    registration_menu,
    sex_menu,
    preferred_sex_menu,
    gap_menu,
    format_menu,
)
from bot.database import save_user_identity


router = Router()


@router.message(Command("register"))
@router.message(F.text == "Заполнить анкету")
async def start_registration(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(RegistrationStates.display_name)
    await message.answer(
        "Как тебя называть в анкете?",
        reply_markup=registration_menu,
    )


@router.message(Command("cancel"))
@router.message(F.text == "Отменить заполнение")
async def cancel_registration(message: Message, state: FSMContext) -> None:
    current_state = await state.get_state()

    if current_state is None:
        await message.answer("Сейчас анкета не заполняется.")
        return

    await state.clear()
    await message.answer(
        "Я отменил заполнение анкеты. Чтобы начать заново, отправь /register.",
        reply_markup=main_menu,
    )


@router.message(RegistrationStates.display_name)
async def process_display_name(message: Message, state: FSMContext) -> None:
    if not message.text or not message.text.strip():
        await message.answer("Напиши имя текстом, пожалуйста.")
        return

    display_name = message.text.strip()

    if display_name.startswith("/"):
        await message.answer(
            "Я жду имя. Введи его текстом или отправь /cancel для отмены."
        )
        return

    await state.update_data(display_name=display_name)
    user = message.from_user
    if user is None:
        await message.answer("Не удалось определить твой Telegram-аккаунт. Попробуй еще раз.")
        return

    await save_user_identity(
        user_id=user.id,
        display_name=display_name,
        username=user.username,
    )
    await state.set_state(RegistrationStates.sex)
    await message.answer(
        f"Записал имя: {display_name}.\nВыбери свой пол:",
        reply_markup=sex_menu,
    )


@router.message(RegistrationStates.sex)
async def process_sex(message: Message, state: FSMContext) -> None:
    sex_values = {
        "Мужчина": "M",
        "Женщина": "F",
    }
    sex = sex_values.get(message.text)

    if sex is None:
        await message.answer(
            "Выбери «Мужчина» или «Женщина» кнопкой.",
            reply_markup=sex_menu,
        )
        return

    sex_labels = {
        "M": "мужчина",
        "F": "женщина",
    }
    sex_label = sex_labels[sex]

    await state.update_data(sex=sex)
    await state.set_state(RegistrationStates.age)
    await message.answer(
        f"Записал пол: {sex_label}.\nСколько тебе лет? Введи число.",
        reply_markup=registration_menu,
    )


@router.message(RegistrationStates.age)
async def process_age(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введи возраст числом.")
        return

    try:
        age = int(message.text.strip())
    except ValueError:
        await message.answer("Возраст нужно ввести целым числом.")
        return

    if age <= 0:
        await message.answer("Возраст должен быть положительным числом.")
        return

    if age > 120:
        await message.answer("Введи возраст от 1 до 120 лет.")
        return

    await state.update_data(age=age)
    await state.set_state(RegistrationStates.preferred_sex)
    await message.answer(
        f"Записал возраст: {age}.\nКакой пол партнера тебе подходит?",
        reply_markup=preferred_sex_menu,
    )


@router.message(RegistrationStates.preferred_sex)
async def process_preferred_sex(
    message: Message,
    state: FSMContext,
) -> None:
    preferred_sex_values = {
        "Мужчина": "M",
        "Женщина": "F",
        "Любой": "any",
    }
    preferred_sex = preferred_sex_values.get(message.text)

    if preferred_sex is None:
        await message.answer(
            "Выбери «Мужчина», «Женщина» или «Любой» кнопкой.",
            reply_markup=preferred_sex_menu,
        )
        return

    preferred_sex_labels = {
        "M": "мужчина",
        "F": "женщина",
        "any": "любой",
    }

    await state.update_data(preferred_sex=preferred_sex)
    await state.set_state(RegistrationStates.gap)
    await message.answer(
        f"Записал предпочтение: {preferred_sex_labels[preferred_sex]}.\n"
        "На сколько лет может отличаться возраст напарника? "
        "Введи число или нажми «Не важно».",
        reply_markup=gap_menu,
    )


@router.message(RegistrationStates.gap)
async def process_gap(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введи число от 0 до 120 или нажми «Не важно».")
        return

    gap_text = message.text.strip()

    if gap_text == "Не важно":
        gap = -1
        gap_label = "разница в возрасте не важна"
    else:
        try:
            gap = int(gap_text)
        except ValueError:
            await message.answer(
                "Введи целое число от 0 до 120 или нажми «Не важно»."
            )
            return

        if not 0 <= gap <= 120:
            await message.answer(
                "Введи число от 0 до 120 или нажми «Не важно»."
            )
            return

        gap_label = f"допустимая разница – до {gap} лет"

    await state.update_data(gap=gap)
    await state.set_state(RegistrationStates.format)
    await message.answer(
        f"Записал: {gap_label}.\nКакой формат занятий тебе подходит?",
        reply_markup=format_menu,
    )


@router.message(RegistrationStates.format)
async def process_format(message: Message, state: FSMContext) -> None:
    format_values = {
        "Онлайн": "online",
        "Очно": "offline",
        "Любой формат": "any",
    }
    selected_format = format_values.get(message.text)

    if selected_format is None:
        await message.answer(
            "Выбери формат кнопкой: «Онлайн», «Очно» или «Любой формат».",
            reply_markup=format_menu,
        )
        return

    format_labels = {
        "online": "онлайн",
        "offline": "очно",
        "any": "любой",
    }

    await state.update_data(format=selected_format)
    await state.set_state(None)
    await message.answer(
        f"Записал формат: {format_labels[selected_format]}. Остальное позже.",
        reply_markup=main_menu,
    )
