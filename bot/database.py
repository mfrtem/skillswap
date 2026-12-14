from pathlib import Path

import aiosqlite


DATABASE_PATH = Path(__file__).resolve().parent.parent / "db.sqlite3"


async def initialize_database() -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                display_name TEXT NOT NULL,
                username TEXT
            )
            """
        )
        await db.commit()


async def save_user_identity(
    user_id: int,
    display_name: str,
    username: str | None,
) -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            """
            INSERT INTO users (user_id, display_name, username)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                display_name = excluded.display_name,
                username = excluded.username
            """,
            (user_id, display_name, username),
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