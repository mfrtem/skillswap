FEATURE_NAMES = [
    "direct_skill_score",
    "reverse_skill_score",
    "buddy_skill_score",
    "has_top1_match",
    "sex_match",
    "reverse_sex_match",
    "direct_are_score"
    "reverse_are_score",
    "format_match",
]

def directed_skill_score(wants:list[tuple[str,int]], teaches:list[tuple[str, int]]) -> float:
    """
    функия которая считает скор для совпадения навыков что пользователь хочет получить с тем что ему могут предложить
    :param wants: список того что хочет получить с приоритетами
    :param teaches: список того что может предложить с приоритетами
    :return: их уровень совпадения, лежит от 0 до 1
    """
    if not wants or not teaches :
        return 0.0
    # владеет скилами от 1 до 3 т.е при владении 1 получает 3 поинта в копилку
    learn_map = {skill.lower(): 4 - rank for skill, rank in teaches}

    matched = 0
    max_matched = 0
    for skill , rank in  wants:
        low_skill = skill.lower()
        want_score = 4 - rank
        max_matched += want_score * 3  # знаменатель в лучшем случае если все навыки перца учитель знает на максимум
        if low_skill in learn_map:
            matched += want_score * learn_map[low_skill]

    return matched / max_matched if max_matched else 0.0

def age_calcul(diff:int, gap: int| None  ) -> float:
    """
    Функция для подсчета скора возраста
    :param diff: разность возрастов
    :param gap: приемлемый разброс
    :return: скор
    """
    # нейтральный геп, аналог эни
    if gap == -1 :
        return 1.0
    return float(1 / ( 1 + diff / (gap + 1)))

# Сборка всех 8 признаков для пары анкет
def extract_features(profile: dict, candidate: dict) -> list[float]:
    """
    Функция приводящая словарь с параметрами из базы данных в понятные признаки для обучения
    :param profile: анкета пользователя ДЛЯ которого подбираем
    :param candidate: анкета пользователя КОТОРОГО рассматриваем
    :return: direct_skill_score - скор совпаления интересов для пользователя
        reverse_skill_score - скор совпадения интересов для партнера
        buddy_skill_score - скор который покажет их пересечения по желанию изучить, подойдет для совместного обучения
        has_top1_match - скор, показывающий имеет ли учитель навыки на первостепенное желание
        sex_match - бинарный скор совпадение по полу для пользователя
        reverse_sex_match - бинарынй совпадения по полу для партнера
        age_score - скор для возраста
        format_match - совпадения по формату
    """
    p_learn = profile.get("wants_to_learn", [])
    p_teach = profile.get("can_teach", [])
    c_learn = candidate.get("wants_to_learn", [])
    c_teach = candidate.get("can_teach", [])

    direct_skill_score = directed_skill_score(p_learn, c_teach)
    reverse_skill_score = directed_skill_score(c_learn, p_teach)

# приемущественно для скилов которые никто не может затичить
    p_learn_set = {s.lower() for s, _ in p_learn}
    c_learn_set = {s.lower() for s, _ in c_learn}
    union_learn = p_learn_set | c_learn_set
    buddy_skill_score = (
        len(p_learn_set & c_learn_set) / len(union_learn) if union_learn else 0.0
    )

    c_teach_set = {s.lower() for s, _ in c_teach}
    top1_skills = [s.lower() for s, rank in p_learn if rank == 1]
    has_top1_match = 1.0 if any(s in c_teach_set for s in top1_skills) else 0.0

# предпочтения по полу чекаем
    p_pref_sex = profile.get("preferred_sex", "any")
    c_pref_sex = candidate.get("preferred_sex", "any")
    sex_match = 1.0 if p_pref_sex in ("any", candidate.get("sex")) else 0.0
    reverse_sex_match = 1.0 if c_pref_sex in ("any", profile.get("sex")) else 0.0
# по возрасту
    p_age = profile.get("age")
    c_age = candidate.get("age")
    age_diff = abs(c_age - p_age)

    p_gap = profile.get("gap")
    c_gap = candidate.get("gap")

    direct_are_score = age_calcul(age_diff, c_gap )
    reverse_are_score = age_calcul(age_diff, p_gap )
# митка
    p_fmt = profile.get("format", "any")
    c_fmt = candidate.get("format", "any")
    format_match = 1.0 if ("any" in (p_fmt, c_fmt) or p_fmt == c_fmt) else 0.0

    return [
        direct_skill_score,
        reverse_skill_score,
        buddy_skill_score,
        has_top1_match,
        sex_match,
        reverse_sex_match,
        direct_are_score,
        reverse_are_score,
        format_match
    ]

def build_reason(profile: dict, candidate: dict) -> str:
    """
    Функция для выводов сообщений после того как мы разберем все данные, из частей собирает нам ответ пользователю по парметрам
    :param profile: анкета пользователя
    :param candidate: анкета кандидата
    :return: выводим корректное сообщение
    """

    parts = []

    p_learn = {s.lower(): s for s, _ in profile.get("wants_to_learn", [])}
    p_teach = {s.lower(): s for s, _ in profile.get("can_teach", [])}
    c_learn = {s.lower(): s for s, _ in candidate.get("wants_to_learn", [])}
    c_teach = {s.lower(): s for s, _ in candidate.get("can_teach", [])}

    ready_word = "готова" if candidate.get("sex") == "F" else "готов"

    direct = [p_learn[k] for k in p_learn if k in c_teach]
    if direct:
        parts.append(f"{ready_word} помочь с {', '.join(direct)}")

    reverse = [p_teach[k] for k in p_teach if k in c_learn]
    if reverse:
        parts.append(f"хочет изучать {', '.join(reverse)}")

    buddy = [p_learn[k] for k in p_learn if k in c_learn and k not in c_teach]
    if buddy:
        parts.append(f"тоже изучает {', '.join(buddy)}")

    if not parts:
        parts.append("вот что нашлось по вашим предпочтениям")

    text = "; ".join(parts)
    return text[0].upper() + text[1:] + "."