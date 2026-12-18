import asyncio

from aiogram import Bot, Dispatcher

from bot.config import BOT_TOKEN
from bot.handlers.commands import router as commands_router
from bot.handlers.registration import router as registration_router
from bot.handlers.recommendations import router as recommendations_router

from bot.database import initialize_database

dp = Dispatcher()
dp.include_router(commands_router)
dp.include_router(registration_router)
dp.include_router(recommendations_router)

async def main() -> None:
    await initialize_database()
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())