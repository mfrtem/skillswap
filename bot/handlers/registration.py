from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.states import RegistrationStates


router = Router()


@router.message(Command("register"))
async def start_registration(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(RegistrationStates.display_name)
    await message.answer("Как тебя называть в анкете?")


@router.message(RegistrationStates.display_name)
async def process_display_name(message: Message, state: FSMContext) -> None:
    if not message.text or not message.text.strip():
        await message.answer("Напиши имя текстом, пожалуйста.")
        return

    display_name = message.text.strip()
    await state.update_data(display_name=display_name)
    await state.set_state(None)
    await message.answer(
        f"Записал имя: {display_name}. Остальные вопросы анкеты добавим позже"
    )