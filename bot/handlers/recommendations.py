from aiogram import F, Router
from aiogram.types import Message

from bot.database import (
    get_candidate_profiles,
    get_user_identity,
    get_user_profile,
)
from recommender.predictor import recommend


router = Router()


@router.message(F.text == "Найти напарника")
async def find_partner(message: Message) -> None:
    user = message.from_user

    if user is None:
        await message.answer("Не удалось определить твой Telegram-аккаунт.")
        return

    profile = await get_user_profile(user.id)

    if profile is None:
        await message.answer(
            "Сначала заполни анкету, чтобы искать напарника."
        )
        return

    candidates = await get_candidate_profiles(user.id)
    matches = recommend(profile=profile, candidates=candidates, limit=10)

    if not matches:
        await message.answer("Пока нет новых кандидатов для рекомендаций.")
        return

    messages = ["Вот подходящие напарники:\n"]

    for number, match in enumerate(matches, start=1):
        identity = await get_user_identity(match["id"])

        if identity is None:
            display_name = "Пользователь"
            username = ""
        else:
            display_name = identity["display_name"]
            username = (
                f" (@{identity['username']})"
                if identity["username"]
                else ""
            )

        messages.append(
            f"{number}. {display_name}{username}\n"
            f"Совместимость: {match['score']:.0%}\n"
            f"{match['reason']}"
        )

    await message.answer("\n\n".join(messages))