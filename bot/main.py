import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("Не найден токен бота. Добавьте BOT_TOKEN в файл .env")

dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer("Привет! Это бот SkillSwap.")


@dp.message(Command("help"))
async def help_handler(message: Message) -> None:
    await message.answer(
        "SkillSwap помогает найти партнера для совместного обучения.\n\n"
        "Бот пока в разработке."
    )


async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())