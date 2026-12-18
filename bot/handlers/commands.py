from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from bot.keyboards import main_menu
from bot.database import get_user_identity, get_user_profile
from bot.skill_catalog import get_skill_label


router = Router()


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "Привет! Я SkillSwap — помогаю найти напарника для обмена навыками. "
        "Ты расскажешь, чему хочешь научиться и чем можешь поделиться, а я "
        "подберу подходящие анкеты.\nДля начала нажми «Заполнить анкету».",
        reply_markup=main_menu
        )


def format_profile_skills(
    skills: list[tuple[str, int]],
    rank_labels: dict[int, str],
) -> str:
    if not skills:
        return "—"

    return "\n".join(
        f"• {get_skill_label(name)} — {rank_labels[rank]}"
        for name, rank in skills
    )


def format_age_gap(gap: int) -> str:
    if gap == -1:
        return "не важна"

    if gap % 10 == 1 and gap % 100 != 11:
        unit = "года"
    else:
        unit = "лет"

    return f"до {gap} {unit}"


@router.message(F.text == "Моя анкета")
async def show_profile(message: Message) -> None:
    user = message.from_user

    if user is None:
        await message.answer("Не удалось определить твой Telegram-аккаунт.")
        return

    profile = await get_user_profile(user.id)
    identity = await get_user_identity(user.id)

    if profile is None:
        await message.answer(
            "Анкета пока не заполнена. Нажми «Заполнить анкету», чтобы начать.",
            reply_markup=main_menu,
        )
        return

    display_name = (
        identity["display_name"] if identity is not None else "Пользователь"
    )

    sex_labels = {"M": "Мужчина", "F": "Женщина"}
    preferred_sex_labels = {
        "M": "Мужчина",
        "F": "Женщина",
        "any": "Любой",
    }
    format_labels = {
        "online": "Онлайн",
        "offline": "Очно",
        "any": "Любой формат",
    }
    learn_rank_labels = {
        1: "высокий приоритет",
        2: "средний приоритет",
        3: "низкий приоритет",
    }
    teach_rank_labels = {
        1: "продвинутый уровень",
        2: "средний уровень",
        3: "базовый уровень",
    }

    gap_text = format_age_gap(profile["gap"])

    text = (
        f"Твоя анкета — {display_name}\n"
        f"Возраст: {profile['age']}\n"
        f"Пол: {sex_labels.get(profile['sex'], profile['sex'])}\n"
        f"Пол напарника: "
        f"{preferred_sex_labels.get(profile['preferred_sex'], profile['preferred_sex'])}\n"
        f"Разница в возрасте: {gap_text}\n"
        f"Формат: {format_labels.get(profile['format'], profile['format'])}\n\n"
        "Хочу изучать:\n"
        f"{format_profile_skills(profile['wants_to_learn'], learn_rank_labels)}\n\n"
        "Могу помочь:\n"
        f"{format_profile_skills(profile['can_teach'], teach_rank_labels)}\n\n"
        "Чтобы изменить анкету, нажми «Заполнить анкету»."
    )

    await message.answer(text, reply_markup=main_menu)


@router.message(Command("help"))
@router.message(F.text == "Помощь")
async def help_handler(message: Message) -> None:
    help_text = (
        "SkillSwap помогает найти человека для совместного обучения.\n\n"
        "• «Заполнить анкету» — создать или обновить профиль.\n"
        "• «Моя анкета» — посмотреть сохранённые данные.\n"
        "• «Найти напарника» — просматривать рекомендации по одной.\n\n"
        "В карточке рекомендации видны имя, возраст, пол, оценка совместимости "
        "и причина рекомендации. Нажми ❤️ «Лайк» или 👎 «Пропустить». Если лайк взаимный, "
        "бот пришлёт вам username друг друга!\n\n"
        "Доступные команды:\n"
        "/start – начать работу\n"
        "/register – начать заполнение анкеты\n"
        "/cancel – отменить заполнение анкеты\n"
        "/help – показать эту справку"
    )
    await message.answer(help_text, reply_markup=main_menu)
