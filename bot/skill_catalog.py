from difflib import get_close_matches


SKILL_ALIASES = {
    "python": "Python",
    "питон": "Python",
    "пайтон": "Python",
    "java": "Java",
    "джава": "Java",
    "english": "English",
    "английский": "English",
    "английский язык": "English",
    "англ": "English",
    "англ яз": "English",
}

def normalize_skill_name(value: str) -> str | None:
    normalized_value = " ".join(value.casefold().replace(".", " ").split())
    return SKILL_ALIASES.get(normalized_value)

def suggest_skill_name(value: str) -> str | None:
    normalized_value = " ".join(
        value.casefold().replace(".", " ").split()
    )

    normalized_aliases = {
        " ".join(alias.casefold().replace(".", " ").split()): skill_name
        for alias, skill_name in SKILL_ALIASES.items()
    }

    matches = get_close_matches(
        normalized_value,
        normalized_aliases,
        n=1,
        cutoff=0.72,
    )

    if not matches:
        return None

    return normalized_aliases[matches[0]]