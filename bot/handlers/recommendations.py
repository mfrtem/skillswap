from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

from bot.database import (
    get_candidate_profiles,
    get_user_identity,
    get_user_profile,
    save_user_swipe,
)
from bot.keyboards import swipe_menu
from recommender.predictor import recommend


router = Router()

async def build_candidate_card(
        user_id: int,
) -> tuple[str, int | None]:
    profile = await get_user_profile(user_id)

    if profile is None:
        return "Сначала заполни анкету, чтобы искать напарника.", None

    candidates = await get_candidate_profiles(user_id)
    matches = recommend(profile=profile, candidates=candidates, limit=1)

    if not matches:
        return "Пока нет новых кандидатов для рекомендаций.", None

    match = matches[0]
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

    text = (
        f"{display_name}{username}\n"
        f"Совместимость: {match['score']:.0%}\n"
        f"{match['reason']}"
    )

    return text, match["id"]

@router.message(F.text == "Найти напарника")
async def find_partner(message: Message) -> None:
    user = message.from_user

    if user is None:
        await message.answer("Не удалось определить твой Telegram-аккаунт.")
        return

    text, candidate_id = await build_candidate_card(user.id)

    await message.answer(
        text,
        reply_markup=swipe_menu(candidate_id) if candidate_id is not None else None,
    )

@router.callback_query(F.data.startswith("swipe:"))
async def process_swipe(callback: CallbackQuery) -> None:
    data = callback.data or ""

    try:
        prefix, action, candidate_id_text = data.split(":", maxsplit=2)
        candidate_id = int(candidate_id_text)
    except ValueError:
        await callback.answer("Не удалось обработать выбор.", show_alert=True)
        return

    if prefix != "swipe" or action not in {"like", "skip"}:
        await callback.answer("Не удалось обработать выбор.", show_alert=True)
        return

    await save_user_swipe(
        from_user_id=callback.from_user.id,
        to_user_id=candidate_id,
        action=action,
    )

    if isinstance(callback.message, Message):
        await callback.message.edit_reply_markup(reply_markup=None)

    await callback.answer(
        "Лайк сохранен." if action == "like" else "Кандидат пропущен."
    )

    text, next_candidate_id = await build_candidate_card(callback.from_user.id)

    await callback.bot.send_message(
        chat_id=callback.from_user.id,
        text=text,
        reply_markup=(
            swipe_menu(next_candidate_id)
            if next_candidate_id is not None
            else None
        ),
    )