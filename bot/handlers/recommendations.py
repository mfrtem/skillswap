from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramForbiddenError
from aiogram.types import CallbackQuery, Message

from bot.database import (
    get_candidate_profiles,
    get_swipe_action,
    get_user_identity,
    get_user_profile,
    save_user_swipe,
)
from bot.keyboards import incoming_like_menu, swipe_menu
from bot.skill_catalog import get_skill_label
from recommender.predictor import recommend


router = Router()


def format_skill_names(skill_names: list[str]) -> str:
    labels = [f"«{get_skill_label(name)}»" for name in skill_names]

    if len(labels) == 1:
        return labels[0]

    return f"{', '.join(labels[:-1])} и {labels[-1]}"


def build_match_details(profile: dict, candidate: dict) -> str:
    wants = {
        name.casefold(): name 
        for name, _ in profile.get("wants_to_learn", [])
    }
    teaches = {
        name.casefold(): name 
        for name, _ in profile.get("can_teach", [])
    }
    candidate_wants = {
        name.casefold()
        for name, _ in candidate.get("wants_to_learn", [])
    }
    candidate_teaches = {
        name.casefold()
        for name, _ in candidate.get("can_teach", [])
    }

    details = []

    can_help = [
        wants[name]
        for name in wants
        if name in candidate_teaches
    ]
    if can_help:
        noun = "навыком" if len(can_help) == 1 else "навыками"
        details.append(
            f"Может помочь с {noun} {format_skill_names(can_help)}."
        )

    can_learn = [
        teaches[name]
        for name in teaches
        if name in candidate_wants
    ]
    if can_learn:
        details.append(
            f"Может учиться у тебя: {format_skill_names(can_learn)}."
        )

    shared = [
        wants[name]
        for name in wants
        if name in candidate_wants and name not in candidate_teaches
    ]
    if shared:
        details.append(
            f"Оба хотите изучать: {format_skill_names(shared)}."
        )

    if not details:
        return "Есть совпадение по другим предпочтениям."

    return "\n".join(details)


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
    candidate = next(
        candidate
        for candidate in candidates
        if candidate["id"] == match["id"]
    )
    identity = await get_user_identity(match["id"])

    display_name = (
        identity["display_name"] if identity is not None else "Пользователь"
    )
    sex_labels = {
        "M": "Мужчина",
        "F": "Женщина",
    }
    sex_label = sex_labels.get(candidate["sex"], "Не указан")
    match_details = build_match_details(profile, candidate)

    text = (
        f"{display_name}\n"
        f"Возраст: {candidate['age']}\n"
        f"Пол: {sex_label}\n"
        f"Совместимость: {match['score']:.0%}\n"
        f"{match_details}"
    )

    return text, match["id"]


async def build_incoming_like_card(
    user_id: int,
    liker_id: int,
) -> str:
    """Show the liker’s profile and compatibility before the user responds."""
    profile = await get_user_profile(user_id)
    liker = await get_user_profile(liker_id)
    identity = await get_user_identity(liker_id)

    if profile is None or liker is None:
        return "Кому-то понравилась твоя анкета. Ответишь взаимно?"

    display_name = (
        identity["display_name"] if identity is not None else "Пользователь"
    )
    sex_labels = {"M": "Мужчина", "F": "Женщина"}
    match = recommend(profile=profile, candidates=[liker], limit=1)
    compatibility = f"{match[0]['score']:.0%}" if match else "—"
    match_details = build_match_details(profile, liker)

    return (
        "Тебе поставили лайк!\n\n"
        f"{display_name}\n"
        f"Возраст: {liker['age']}\n"
        f"Пол: {sex_labels.get(liker['sex'], 'Не указан')}\n"
        f"Совместимость: {compatibility}\n"
        f"{match_details}\n\n"
        "Ответишь взаимно?"
    )


async def notify_mutual_match(
    bot: Bot,
    first_user_id: int,
    second_user_id: int,
) -> None:
    first_identity = await get_user_identity(first_user_id)
    second_identity = await get_user_identity(second_user_id)

    if first_identity is None or second_identity is None:
        return

    first_contact = (
        f"@{first_identity['username']}"
        if first_identity["username"]
        else first_identity["display_name"]
    )
    second_contact = (
        f"@{second_identity['username']}"
        if second_identity["username"]
        else second_identity["display_name"]
    )

    for recipient_id, partner_contact in (
        (first_user_id, second_contact),
        (second_user_id, first_contact),
    ):
        try:
            await bot.send_message(
                chat_id=recipient_id,
                text=(
                    "У вас взаимный лайк!\n"
                    f"Username напарника: {partner_contact}"
                ),
            )
        except TelegramForbiddenError:
            continue


@router.message(F.text == "Найти напарника")
async def find_partner(message: Message) -> None:
    user = message.from_user

    if user is None:
        await message.answer("Не удалось определить твой Telegram-аккаунт.")
        return

    text, candidate_id = await build_candidate_card(user.id)

    await message.answer(
        text,
        reply_markup=(
            swipe_menu(candidate_id)
            if candidate_id is not None
            else None
        ),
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

    user_id = callback.from_user.id
    existing_action = await get_swipe_action(user_id, candidate_id)

    if existing_action is not None:
        await callback.answer("Ты уже выбрал действие для этой анкеты.")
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

    if action == "like":
        reverse_action = await get_swipe_action(candidate_id, user_id)

        if reverse_action == "like":
            await notify_mutual_match(callback.bot, user_id, candidate_id)
        elif reverse_action is None:
            try:
                await callback.bot.send_message(
                    chat_id=candidate_id,
                    text=await build_incoming_like_card(
                        user_id=candidate_id,
                        liker_id=user_id,
                    ),
                    reply_markup=incoming_like_menu(user_id),
                )
            except TelegramForbiddenError:
                await callback.bot.send_message(
                    chat_id=user_id,
                    text=(
                        "Лайк сохранен, но не удалось отправить уведомление "
                        "кандидату. Возможно, он заблокировал бота."
                    ),
                )

    text, next_candidate_id = await build_candidate_card(user_id)

    await callback.bot.send_message(
        chat_id=user_id,
        text=text,
        reply_markup=(
            swipe_menu(next_candidate_id)
            if next_candidate_id is not None
            else None
        ),
    )


@router.callback_query(F.data.startswith("incoming:"))
async def process_incoming_like(callback: CallbackQuery) -> None:
    data = callback.data or ""

    try:
        prefix, action, liker_id_text = data.split(":", maxsplit=2)
        liker_id = int(liker_id_text)
    except ValueError:
        await callback.answer("Не удалось обработать выбор.", show_alert=True)
        return

    if prefix != "incoming" or action not in {"like", "skip"}:
        await callback.answer("Не удалось обработать выбор.", show_alert=True)
        return

    user_id = callback.from_user.id
    incoming_action = await get_swipe_action(liker_id, user_id)

    if incoming_action != "like":
        await callback.answer("Это уведомление уже недействительно.", show_alert=True)
        return

    existing_action = await get_swipe_action(user_id, liker_id)

    if existing_action is not None:
        await callback.answer("Ты уже ответил на этот лайк.")
        return

    await save_user_swipe(
        from_user_id=user_id,
        to_user_id=liker_id,
        action=action,
    )

    if isinstance(callback.message, Message):
        await callback.message.edit_reply_markup(reply_markup=None)

    await callback.answer(
        "Лайк отправлен." if action == "like" else "Ответ сохранен."
    )

    if action == "like":
        await notify_mutual_match(callback.bot, user_id, liker_id)
