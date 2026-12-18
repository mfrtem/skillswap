from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from bot.states import RegistrationStates
from bot.keyboards import (
    main_menu,
    registration_menu,
    sex_menu,
    preferred_sex_menu,
    gap_menu,
    format_menu,
    skill_more_menu,
    skill_rank_menu,
    skill_suggestion_menu,
)
from bot.database import save_user_profile
from bot.skill_catalog import (
    get_skill_label,
    normalize_skill_name,
    suggest_skill_name,
)


router = Router()


@router.message(Command("register"))
@router.message(F.text == "Заполнить анкету")
async def start_registration(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(RegistrationStates.display_name)
    await message.answer(
        "Как тебя называть в анкете?",
        reply_markup=registration_menu,
    )


@router.message(Command("cancel"))
@router.message(F.text == "Отменить заполнение")
async def cancel_registration(message: Message, state: FSMContext) -> None:
    current_state = await state.get_state()

    if current_state is None:
        await message.answer("Сейчас анкета не заполняется.")
        return

    await state.clear()
    await message.answer(
        "Я отменил заполнение анкеты. Чтобы начать заново, отправь /register.",
        reply_markup=main_menu,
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
    await state.set_state(RegistrationStates.sex)
    await message.answer(
        f"Записал имя: {display_name}.\nВыбери свой пол:",
        reply_markup=sex_menu,
    )


@router.message(RegistrationStates.sex)
async def process_sex(message: Message, state: FSMContext) -> None:
    sex_values = {
        "Мужчина": "M",
        "Женщина": "F",
    }
    sex = sex_values.get(message.text)

    if sex is None:
        await message.answer(
            "Выбери «Мужчина» или «Женщина» кнопкой.",
            reply_markup=sex_menu,
        )
        return

    sex_labels = {
        "M": "мужчина",
        "F": "женщина",
    }
    sex_label = sex_labels[sex]

    await state.update_data(sex=sex)
    await state.set_state(RegistrationStates.age)
    await message.answer(
        f"Записал пол: {sex_label}.\nСколько тебе лет? Введи число.",
        reply_markup=registration_menu,
    )


@router.message(RegistrationStates.age)
async def process_age(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введи возраст числом.")
        return

    try:
        age = int(message.text.strip())
    except ValueError:
        await message.answer("Возраст нужно ввести целым числом.")
        return

    if age <= 0:
        await message.answer("Возраст должен быть положительным числом.")
        return

    if age > 120:
        await message.answer("Введи возраст от 1 до 120 лет.")
        return

    await state.update_data(age=age)
    await state.set_state(RegistrationStates.preferred_sex)
    await message.answer(
        f"Записал возраст: {age}.\nКакой пол партнера тебе подходит?",
        reply_markup=preferred_sex_menu,
    )


@router.message(RegistrationStates.preferred_sex)
async def process_preferred_sex(
    message: Message,
    state: FSMContext,
) -> None:
    preferred_sex_values = {
        "Мужчина": "M",
        "Женщина": "F",
        "Любой": "any",
    }
    preferred_sex = preferred_sex_values.get(message.text)

    if preferred_sex is None:
        await message.answer(
            "Выбери «Мужчина», «Женщина» или «Любой» кнопкой.",
            reply_markup=preferred_sex_menu,
        )
        return

    preferred_sex_labels = {
        "M": "мужчина",
        "F": "женщина",
        "any": "любой",
    }

    await state.update_data(preferred_sex=preferred_sex)
    await state.set_state(RegistrationStates.gap)
    await message.answer(
        f"Записал предпочтение: {preferred_sex_labels[preferred_sex]}.\n"
        "На сколько лет может отличаться возраст напарника? "
        "Введи число или нажми «Не важно».",
        reply_markup=gap_menu,
    )


@router.message(RegistrationStates.gap)
async def process_gap(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введи число от 0 до 120 или нажми «Не важно».")
        return

    gap_text = message.text.strip()

    if gap_text == "Не важно":
        gap = -1
        gap_label = "разница в возрасте не важна"
    else:
        try:
            gap = int(gap_text)
        except ValueError:
            await message.answer(
                "Введи целое число от 0 до 120 или нажми «Не важно»."
            )
            return

        if not 0 <= gap <= 120:
            await message.answer(
                "Введи число от 0 до 120 или нажми «Не важно»."
            )
            return

        gap_label = f"допустимая разница – до {gap} лет"

    await state.update_data(gap=gap)
    await state.set_state(RegistrationStates.format)
    await message.answer(
        f"Записал: {gap_label}.\nКакой формат занятий тебе подходит?",
        reply_markup=format_menu,
    )


@router.message(RegistrationStates.format)
async def process_format(message: Message, state: FSMContext) -> None:
    format_values = {
        "Онлайн": "online",
        "Очно": "offline",
        "Любой формат": "any",
    }
    selected_format = format_values.get(message.text)

    if selected_format is None:
        await message.answer(
            "Выбери формат кнопкой: «Онлайн», «Очно» или «Любой формат».",
            reply_markup=format_menu,
        )
        return

    format_labels = {
        "online": "онлайн",
        "offline": "очно",
        "any": "любой",
    }

    await state.update_data(format=selected_format)
    await state.set_state(RegistrationStates.wants_to_learn)
    await message.answer(
        f"Записал формат: {format_labels[selected_format]}.\n\n"
        "Какой навык ты хочешь изучать?\nНапиши его название.",
        reply_markup=registration_menu,
    )


@router.message(RegistrationStates.wants_to_learn)
async def process_want_to_learn(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text or not message.text.strip():
        await message.answer(
            "Напиши название навыка текстом.",
            reply_markup=registration_menu,
        )
        return

    skill_name = normalize_skill_name(message.text)

    if skill_name is None:
        suggested_skill = suggest_skill_name(message.text)

        if suggested_skill is not None:
            await state.update_data(
                suggested_skill=suggested_skill,
                pending_skill_list="wants_to_learn",
            )
            await state.set_state(RegistrationStates.confirm_skill)
            await message.answer(
                f"Похожий навык в каталоге: «{get_skill_label(suggested_skill)}». Подходит?",
                reply_markup=skill_suggestion_menu,
            )
            return

        await message.answer(
            "Не нашел такой навык в каталоге. "
            "Проверь написание или введи другой навык.",
            reply_markup=registration_menu,
        )
        return

    data = await state.get_data()
    wants_to_learn = data.get("wants_to_learn", [])

    if any(existing_skill == skill_name for existing_skill, _ in wants_to_learn):
        await message.answer(
            f"{get_skill_label(skill_name)} уже есть в списке. Введи другой навык.",
            reply_markup=registration_menu,
        )
        return

    await state.update_data(pending_learn_skill=skill_name)
    await state.set_state(RegistrationStates.learn_priority)
    await message.answer(
        f"Нашел навык: {get_skill_label(skill_name)}.\n"
        "Выбери приоритет: 1 — самый высокий, "
        "2 — средний, 3 — самый низкий.",
        reply_markup=skill_rank_menu,
    )


@router.message(RegistrationStates.confirm_skill)
async def process_confirm_skill(
    message: Message,
    state: FSMContext,
) -> None:
    data = await state.get_data()
    skill_list_name = data.get("pending_skill_list")

    input_states = {
        "wants_to_learn": RegistrationStates.wants_to_learn,
        "can_teach": RegistrationStates.can_teach,
    }
    input_state = input_states.get(skill_list_name)

    if input_state is None:
        await state.set_state(RegistrationStates.wants_to_learn)
        await message.answer(
            "Напиши название навыка заново.",
            reply_markup=registration_menu,
        )
        return
    
    if message.text == "Ввести заново":
        await state.update_data(
            suggested_skill=None,
            pending_skill_list=None,
        )
        await state.set_state(input_state)
        await message.answer(
            "Хорошо. Напиши название навыка заново.",
            reply_markup=registration_menu,
        )
        return

    if message.text != "Да, это он":
        await message.answer(
            "Подтверди предложенный навык или выбери «Ввести заново».",
            reply_markup=skill_suggestion_menu,
        )
        return

    skill_name = data.get("suggested_skill")

    if skill_name is None:
        await state.set_state(input_state)
        await message.answer(
            "Не удалось получить название навыка. Напиши его еще раз.",
            reply_markup=registration_menu,
        )
        return

    existing_skills = data.get(skill_list_name, [])

    if any(existing_skill == skill_name for existing_skill, _ in existing_skills):
        await state.update_data(
            suggested_skill=None,
            pending_skill_list=None,
        )
        await state.set_state(input_state)
        await message.answer(
            f"{get_skill_label(skill_name)} уже есть в списке. Введи другой навык.",
            reply_markup=registration_menu,
        )
        return

    if skill_list_name == "wants_to_learn":
        next_state = RegistrationStates.learn_priority
        pending_key = "pending_learn_skill"
        prompt = (
            f"Записал навык: {get_skill_label(skill_name)}.\n"
            "Выбери приоритет: 1 — самый высокий, "
            "2 — средний, 3 — самый низкий."   
        )
    else:
        next_state = RegistrationStates.teach_level
        pending_key = "pending_teach_skill"
        prompt = (
            f"Нашел навык: {get_skill_label(skill_name)}.\n"
            "Выбери уровень владения: 1 – продвинутый, " 
            "2 – средний, 3 – базовый."
        )

    await state.update_data(
        **{
            pending_key: skill_name,
            "suggested_skill": None,
            "pending_skill_list": None,
        }
    )
    await state.set_state(next_state)
    await message.answer(prompt, reply_markup=skill_rank_menu)


@router.message(RegistrationStates.learn_priority)
async def process_learn_priority(
    message: Message,
    state: FSMContext,
) -> None:
    priority_values = {
        "1": 1,
        "2": 2,
        "3": 3,
    }
    priority = priority_values.get(message.text.strip() if message.text else "")

    if priority is None:
        await message.answer(
            "Выбери кнопкой: 1 — самый высокий приоритет, "
            "2 — средний, 3 — самый низкий.",
            reply_markup=skill_rank_menu,
        )
        return

    data = await state.get_data()
    skill_name = data.get("pending_learn_skill")

    if skill_name is None:
        await state.set_state(RegistrationStates.wants_to_learn)
        await message.answer(
            "Не удалось получить навык. Напиши его еще раз.",
            reply_markup=registration_menu,
        )
        return

    wants_to_learn = data.get("wants_to_learn", [])
    wants_to_learn.append((skill_name, priority))

    await state.update_data(
        wants_to_learn=wants_to_learn,
        pending_learn_skill=None,
    )
    await state.set_state(RegistrationStates.learn_more)
    await message.answer(
        f"Добавил {get_skill_label(skill_name)} с приоритетом {priority}. "
        "Добавить еще навык или закончить список?",
        reply_markup=skill_more_menu,
    )


@router.message(RegistrationStates.learn_more)
async def process_learn_more(
    message: Message,
    state: FSMContext,
) -> None:
    if message.text == "Добавить еще":
        await state.set_state(RegistrationStates.wants_to_learn)
        await message.answer(
            "Напиши название следующего навыка.",
            reply_markup=registration_menu,
        )
        return

    if message.text == "Готово":
        await state.set_state(RegistrationStates.can_teach)
        await message.answer(
            "Каким навыком ты готов обучать?\nНапиши его название.",
            reply_markup=registration_menu,
        )
        return

    await message.answer(
        "Выбери «Добавить еще» или «Готово».",
        reply_markup=skill_more_menu,
    )


@router.message(RegistrationStates.can_teach)
async def process_can_teach(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text or not message.text.strip():
        await message.answer(
            "Напиши название навыка текстом.",
            reply_markup=registration_menu,
        )
        return

    skill_name = normalize_skill_name(message.text)

    if skill_name is None:
        suggested_skill = suggest_skill_name(message.text)

        if suggested_skill is not None:
            await state.update_data(
                suggested_skill=suggested_skill,
                pending_skill_list="can_teach",
            )
            await state.set_state(RegistrationStates.confirm_skill)
            await message.answer(
                f"Похожий навык в каталоге: «{get_skill_label(suggested_skill)}». Подходит?",
                reply_markup=skill_suggestion_menu,
            )
            return

        await message.answer(
            "Не нашел такой навык в каталоге. "
            "Проверь написание или введи другой навык.",
            reply_markup=registration_menu,
        )
        return

    data = await state.get_data()
    can_teach = data.get("can_teach", [])

    if any(existing_skill == skill_name for existing_skill, _ in can_teach):
        await message.answer(
            f"{get_skill_label(skill_name)} уже есть в списке. Введи другой навык.",
            reply_markup=registration_menu,
        )
        return

    await state.update_data(pending_teach_skill=skill_name)
    await state.set_state(RegistrationStates.teach_level)
    await message.answer(
        f"Нашел навык: {get_skill_label(skill_name)}.\n"
        "Выбери уровень владения: 1 – продвинутый, "
        "2 – средний, 3 – базовый.",
        reply_markup=skill_rank_menu,
    )


@router.message(RegistrationStates.teach_level)
async def process_teach_level(
    message: Message,
    state: FSMContext,
) -> None:
    level_values = {
        "1": 1,
        "2": 2,
        "3": 3,
    }
    level = level_values.get(message.text.strip() if message.text else "")

    if level is None:
        await message.answer(
            "Выбери кнопкой: 1 – продвинутый, 2 – средний, 3 – базовый.",
            reply_markup=skill_rank_menu,
        )
        return

    data = await state.get_data()
    skill_name = data.get("pending_teach_skill")

    if skill_name is None:
        await state.set_state(RegistrationStates.can_teach)
        await message.answer(
            "Не удалось получить навык. Напиши его еще раз.",
            reply_markup=registration_menu,
        )
        return

    can_teach = data.get("can_teach", [])
    can_teach.append((skill_name, level))

    level_labels = {
        1: "продвинутый",
        2: "средний",
        3: "базовый",
    }

    await state.update_data(
        can_teach=can_teach,
        pending_teach_skill=None,
    )
    await state.set_state(RegistrationStates.teach_more)
    await message.answer(
        f"Добавил {get_skill_label(skill_name)}, уровень – {level_labels[level]}. "
        "Добавить еще навык или закончить список?",
        reply_markup=skill_more_menu,
    )


@router.message(RegistrationStates.teach_more)
async def process_teach_more(
    message: Message,
    state: FSMContext,
) -> None:
    if message.text == "Добавить еще":
        await state.set_state(RegistrationStates.can_teach)
        await message.answer(
            "Напиши название следующего навыка.",
            reply_markup=registration_menu,
        )
        return

    if message.text == "Готово":
        data = await state.get_data()
        user = message.from_user

        if user is None:
            await message.answer(
                "Не удалось определить твой Telegram-аккаунт. Попробуй позже."
            )
            return

        await save_user_profile(
            user_id=user.id,
            display_name=data["display_name"],
            username=user.username,
            age=data["age"],
            sex=data["sex"],
            preferred_sex=data["preferred_sex"],
            gap=data["gap"],
            format=data["format"],
            wants_to_learn=data["wants_to_learn"],
            can_teach=data["can_teach"],
        )

        await state.clear()
        await message.answer(
            "Анкета сохранена. На этом пока закончили заполнение анкеты.",
            reply_markup=main_menu,
        )
        return

    await message.answer(
        "Выбери «Добавить еще» или «Готово».",
        reply_markup=skill_more_menu,
    )