from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message


router = Router()


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer("Привет! Это бот SkillSwap.")


@router.message(Command("help"))
async def help_handler(message: Message) -> None:
    await message.answer(
        "SkillSwap помогает найти партнера для совместного обучения.\n\n"
        "Бот пока в разработке."
    )
