import asyncio

from bot.database import initialize_database, save_user_profile

DEMO_USERS = [
    {
        "user_id": 1001,
        "display_name": "Алина",
        "username": "alina_eng",
        "age": 20,
        "sex": "F",
        "preferred_sex": "any",
        "gap": 5,
        "format": "online",
        "wants_to_learn": [("Python", 1), ("SQL", 2)],
        "can_teach": [("English", 1), ("Figma", 2)],
    },
    {
        "user_id": 1002,
        "display_name": "Максим",
        "username": "max_ml",
        "age": 22,
        "sex": "M",
        "preferred_sex": "any",
        "gap": 4,
        "format": "any",
        "wants_to_learn": [("Guitar", 1), ("English", 2)],
        "can_teach": [("Python", 1), ("Machine Learning", 2), ("SQL", 3)],
    },
    {
        "user_id": 1003,
        "display_name": "Софья",
        "username": "sofia_ui",
        "age": 21,
        "sex": "F",
        "preferred_sex": "any",
        "gap": 5,
        "format": "online",
        "wants_to_learn": [("Python", 1), ("Machine Learning", 2)],
        "can_teach": [("Figma", 1), ("English", 2)],
    },
    {
        "user_id": 1004,
        "display_name": "Артём",
        "username": "artem_guitar",
        "age": 23,
        "sex": "M",
        "preferred_sex": "any",
        "gap": 6,
        "format": "offline",
        "wants_to_learn": [("Python", 1), ("SQL", 2)],
        "can_teach": [("Guitar", 1), ("Chess", 2)],
    },
    {
        "user_id": 1005,
        "display_name": "Дарья",
        "username": "dasha_data",
        "age": 19,
        "sex": "F",
        "preferred_sex": "F",
        "gap": 3,
        "format": "online",
        "wants_to_learn": [("English", 1), ("Figma", 2)],
        "can_teach": [("SQL", 1), ("Python", 2)],
    },
    {
        "user_id": 1006,
        "display_name": "Егор",
        "username": "egor_chef",
        "age": 24,
        "sex": "M",
        "preferred_sex": "any",
        "gap": 5,
        "format": "any",
        "wants_to_learn": [("English", 1), ("Chess", 2)],
        "can_teach": [("Cooking", 1), ("Guitar", 2)],
    },
    {
        "user_id": 1007,
        "display_name": "Полина",
        "username": "polina_cook",
        "age": 21,
        "sex": "F",
        "preferred_sex": "any",
        "gap": 3,
        "format": "offline",
        "wants_to_learn": [("Figma", 1), ("Guitar", 2)],
        "can_teach": [("English", 1), ("Cooking", 2)],
    },
    {
        "user_id": 1008,
        "display_name": "Кирилл",
        "username": "kirill_chess",
        "age": 25,
        "sex": "M",
        "preferred_sex": "any",
        "gap": 5,
        "format": "online",
        "wants_to_learn": [("Machine Learning", 1), ("English", 2)],
        "can_teach": [("Chess", 1), ("SQL", 2), ("Python", 3)],
    },
    {
        "user_id": 1009,
        "display_name": "Мария",
        "username": "masha_ml",
        "age": 22,
        "sex": "F",
        "preferred_sex": "any",
        "gap": 4,
        "format": "any",
        "wants_to_learn": [("Cooking", 1), ("Figma", 2)],
        "can_teach": [("Machine Learning", 1), ("Python", 2)],
    },
    {
        "user_id": 1010,
        "display_name": "Дмитрий",
        "username": "dima_old",
        "age": 35,
        "sex": "M",
        "preferred_sex": "any",
        "gap": 2,
        "format": "offline",
        "wants_to_learn": [("Chess", 1), ("Figma", 2)],
        "can_teach": [("Guitar", 1), ("Cooking", 2)],
    },
]


async def main() -> None:
    await initialize_database()
    for user in DEMO_USERS:
        await save_user_profile(**user)
    print(f"Добавлено анкет: {len(DEMO_USERS)}")


if __name__ == "__main__":
    asyncio.run(main())