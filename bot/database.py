from pathlib import Path

import aiosqlite


DATABASE_PATH = Path(__file__).resolve().parent.parent / "db.sqlite3"


async def initialize_database() -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON")

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                display_name TEXT NOT NULL,
                username TEXT,
                age INTEGER NOT NULL CHECK (age BETWEEN 1 AND 120),
                sex TEXT NOT NULL CHECK (sex IN ('M', 'F')),
                preferred_sex TEXT NOT NULL
                    CHECK (preferred_sex IN ('M', 'F', 'any')),
                gap INTEGER NOT NULL CHECK (gap BETWEEN -1 AND 120),
                format TEXT NOT NULL
                    CHECK (format IN ('online', 'offline', 'any')) 
            )
            """
        )

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS skills (
                skill_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL
            )
            """
        )

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS user_skills (
                user_id INTEGER NOT NULL,
                skill_id INTEGER NOT NULL,
                role TEXT NOT NULL CHECK (role IN ('learn', 'teach')),
                rank INTEGER NOT NULL CHECK (rank BETWEEN 1 AND 3),
                PRIMARY KEY (user_id, skill_id, role),
                FOREIGN KEY (user_id) REFERENCES users(user_id)
                    ON DELETE CASCADE,
                FOREIGN KEY (skill_id) REFERENCES skills(skill_id)
                    ON DELETE CASCADE
            )
            """
        )

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS swipes (
                from_user_id INTEGER NOT NULL,
                to_user_id INTEGER NOT NULL,
                action TEXT NOT NULL CHECK (action IN ('like', 'skip')),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (from_user_id, to_user_id),
                CHECK (from_user_id != to_user_id),
                FOREIGN KEY (from_user_id) REFERENCES users(user_id)
                    ON DELETE CASCADE,
                FOREIGN KEY (to_user_id) REFERENCES users(user_id)
                    ON DELETE CASCADE
            )
            """
        )

        await db.commit()


async def save_user_profile(
    user_id: int,
    display_name: str,
    username: str | None,
    age: int,
    sex: str,
    preferred_sex: str,
    gap: int,
    format: str,
    wants_to_learn: list[tuple[str, int]],
    can_teach: list[tuple[str, int]],
) -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON")

        await db.execute(
            """
            INSERT INTO users (
                user_id,
                display_name,
                username,
                age,
                sex,
                preferred_sex,
                gap,
                format
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                display_name = excluded.display_name,
                username = excluded.username,
                age = excluded.age,
                sex = excluded.sex,
                preferred_sex = excluded.preferred_sex,
                gap = excluded.gap,
                format = excluded.format
            """,
            (
                user_id,
                display_name,
                username,
                age,
                sex,
                preferred_sex,
                gap,
                format,
            ),
        )

        await db.execute(
            "DELETE FROM user_skills WHERE user_id = ?",
            (user_id,),
        )

        for role, skills in (
            ("learn", wants_to_learn),
            ("teach", can_teach),
        ):
            for skill_name, rank in skills:
                await db.execute(
                    "INSERT OR IGNORE INTO skills (name) VALUES (?)",
                    (skill_name,),
                )

                async with db.execute(
                    "SELECT skill_id FROM skills WHERE name = ?",
                    (skill_name,),
                ) as cursor:
                    row = await cursor.fetchone()

                skill_id = row[0]

                await db.execute(
                    """
                    INSERT INTO user_skills (user_id, skill_id, role, rank)
                    VALUES (?, ?, ?, ?)
                    """,
                    (user_id, skill_id, role, rank),
                )
        
        await db.commit()


async def get_user_identity(
    user_id: int,
) -> dict[str, int | str | None] | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            """
            SELECT user_id, display_name, username
            FROM users
            WHERE user_id = ?
            """,
            (user_id,),
        ) as cursor:
            row = await cursor.fetchone()

    if row is None:
        return None

    return {
        "user_id": row["user_id"],
        "display_name": row["display_name"],
        "username": row["username"],
    }


async def get_user_profile(
        user_id: int,
) -> dict[str, int | str | list[tuple[str, int]]] | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            """
            SELECT user_id, age, sex, preferred_sex, gap, format
            FROM users
            WHERE user_id = ?
            """,
            (user_id,),
        ) as cursor:
            row = await cursor.fetchone()

        if row is None:
            return None

        wants_to_learn: list[tuple[str, int]] = []
        can_teach: list[tuple[str, int]] = []

        async with db.execute(
            """
            SELECT skills.name, user_skills.role, user_skills.rank
            FROM user_skills
            JOIN skills ON skills.skill_id = user_skills.skill_id
            WHERE user_skills.user_id = ?
            ORDER BY user_skills.rank, skills.name
            """,
            (user_id,),
        ) as cursor:
            skill_rows = await cursor.fetchall()

    for skill_row in skill_rows:
        skill = (skill_row["name"], skill_row["rank"])

        if skill_row["role"] == "learn":
            wants_to_learn.append(skill)
        else:
            can_teach.append(skill)

    return {
        "id": row["user_id"],
        "wants_to_learn": wants_to_learn,
        "can_teach": can_teach,
        "sex": row["sex"],
        "preferred_sex": row["preferred_sex"],
        "age": row["age"],
        "gap": row["gap"],
        "format": row["format"],
    }


async def get_candidate_profiles(
    user_id: int,
) -> list[dict[str, int | str | list[tuple[str, int]]]]:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            """
            SELECT user_id, age, sex, preferred_sex, gap, format
            FROM users
            WHERE users.user_id != ?
            AND NOT EXISTS (
                SELECT 1
                FROM swipes
                WHERE swipes.from_user_id = ?
                AND swipes.to_user_id = users.user_id
            )
            ORDER BY users.user_id
            """,
            (user_id, user_id),
        ) as cursor:
            candidate_rows = await cursor.fetchall()

        if not candidate_rows:
            return []

        profiles_by_id = {}

        for row in candidate_rows:
            profiles_by_id[row["user_id"]] = {
                "id": row["user_id"],
                "wants_to_learn": [],
                "can_teach": [],
                "sex": row["sex"],
                "preferred_sex": row["preferred_sex"],
                "age": row["age"],
                "gap": row["gap"],
                "format": row["format"],
            }

        async with db.execute(
            """
            SELECT
                user_skills.user_id,
                skills.name,
                user_skills.role,
                user_skills.rank
            FROM user_skills
            JOIN skills ON skills.skill_id = user_skills.skill_id
            WHERE user_skills.user_id != ?
            AND NOT EXISTS (
                SELECT 1
                FROM swipes
                WHERE swipes.from_user_id = ?
                AND swipes.to_user_id = user_skills.user_id
            )
            ORDER BY user_skills.user_id, user_skills.rank, skills.name
            """,
            (user_id, user_id),
        ) as cursor:
            skill_rows = await cursor.fetchall()

    for skill_row in skill_rows:
        profile = profiles_by_id[skill_row["user_id"]]
        skill = (skill_row["name"], skill_row["rank"])

        if skill_row["role"] == "learn":
            profile["wants_to_learn"].append(skill)
        else:
            profile["can_teach"].append(skill)

    return list(profiles_by_id.values())


async def save_user_swipe(
        from_user_id: int,
        to_user_id: int,
        action: str,
) -> None:
    if action not in {"like", "skip"}:
        raise ValueError("Действие должно быть 'like' или 'skip'.")

    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON")
        await db.execute(
            """
            INSERT INTO swipes (from_user_id, to_user_id, action)
            VALUES (?, ?, ?)
            ON CONFLICT(from_user_id, to_user_id) DO NOTHING
            """,
            (from_user_id, to_user_id, action),
        )
        await db.commit()


async def get_swipe_action(
        from_user_id: int,
        to_user_id: int,
) -> str | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            """
            SELECT action
            FROM swipes
            WHERE from_user_id = ? AND to_user_id = ?
            """,
            (from_user_id, to_user_id),
        ) as cursor:
            row = await cursor.fetchone()

    return row[0] if row is not None else None