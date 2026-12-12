from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from bot.keyboards import main_menu


router = Router()


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "Привет! Это бот SkillSwap.",
        reply_markup=main_menu
        )


@router.message(Command("help"))
@router.message(F.text == "Помощь")
async def help_handler(message: Message) -> None:
    help_text = (
        "SkillSwap помогает найти партнера для совместного обучения.\n\n"
        "Доступные команды:\n"
        "/start – начать работу\n"
        "/register – начать заполнение анкеты\n"
        "/cancel – отменить заполнение анкеты\n"
        "/help – показать эту справку"
    )
    await message.answer(help_text, reply_markup=main_menu)
