from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.states import RegistrationStates


router = Router()


@router.message(Command("register"))
@router.message(F.text == "Заполнить анкету")
async def start_registration(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(RegistrationStates.display_name)
    await message.answer("Как тебя называть в анкете?")


@router.message(Command("cancel"))
async def cancel_registration(message: Message, state: FSMContext) -> None:
    current_state = await state.get_state()

    if current_state is None:
        await message.answer("Сейчас анкета не заполняется.")
        return

    await state.clear()
    await message.answer(
        "Я отменил заполнение анкеты. Чтобы начать заново, отправь /register."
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
    await state.set_state(None)
    await message.answer(
        f"Записал имя: {display_name}. Остальные вопросы анкеты добавим позже"
    )