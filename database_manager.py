import sqlite3
from contextlib import contextmanager

from constants import DATABASE_FILENAME
from data_structs import FoodItem
from helper import create_food_item


class Database:

    def __init__(self, database_path: str = DATABASE_FILENAME) -> None:

        self.filename = database_path
        self.initialize()


    def initialize(self) -> None:

        with self.connection() as connection:

            connection.execute("""
                CREATE TABLE IF NOT EXISTS food_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                amount REAL NOT NULL,
                unit TEXT,
                threshold REAL
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS tags (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
                )
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS food_item_tags (
                food_item_id INTEGER NOT NULL,
                tag_id INTEGER NOT NULL,
                PRIMARY KEY (food_item_id, tag_id),
                FOREIGN KEY (food_item_id) REFERENCES food_items(id),
                FOREIGN KEY (tag_id) REFERENCES tags(id)
                )
            """)


    @contextmanager
    def connection(self):

        connection = sqlite3.connect(self.filename)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")

        try:
            with connection:
                yield connection
        finally:
            connection.close()


    def add_food_item(self, name: str, amount: float, unit: str, threshold: float, tags: list[str]) -> None:
        self.food_item_id = None
        with self.connection() as connection:
            result = connection.execute(
                """
                INSERT INTO food_items (name, amount, unit, threshold)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(name) DO NOTHING
                RETURNING id
                """,
                (name, amount, unit, threshold)
            ).fetchone()

            self.food_item_id = result["id"] if result else None

        for tag in tags:
            if self.food_item_id:
                self.add_tag_to_food_item(self.food_item_id, tag)


    def add_tag_to_food_item(self, food_id: int, tag: str) -> None:

        tag = tag.upper()

        with self.connection() as connection:

            connection.execute(
                """
                INSERT INTO tags (name)
                VALUES (?)
                ON CONFLICT(name) DO NOTHING
                """,
                (tag,)
            )

            tag_id = connection.execute(
                "SELECT id FROM tags WHERE name = ?",
                (tag,)
                ).fetchone()["id"]

            connection.execute(
                """
                INSERT INTO food_item_tags (food_item_id, tag_id)
                VALUES (?, ?)
                ON CONFLICT(food_item_id, tag_id) DO NOTHING
                """,
                (food_id, tag_id)
            )


    def delete_tag(self, food_id: int, tag: str) -> None:

        tag = tag.upper()

        with self.connection() as connection:

            tag_id = connection.execute(
                "SELECT id FROM tags WHERE name = ?",
                (tag,)
            ).fetchone()["id"]

            connection.execute(
                "DELETE FROM food_item_tags WHERE food_item_id = ? AND tag_id = ?",
                (food_id, tag_id)
            )


    def delete_food_item(self, item_id: int) -> None:

        with self.connection() as connection:

            connection.execute(
                "DELETE FROM food_item_tags WHERE food_item_id = ?",
                (item_id,)
            )

            connection.execute(
                "DELETE FROM food_items WHERE id = ?",
                (item_id,)
            )


    def get_food_items(self) -> list[FoodItem]:

        with self.connection() as connection:
            cursor = connection.execute(
                "SELECT * FROM food_items"
            )

            food_items: list[FoodItem] = []

            for item in cursor.fetchall():

                tags = connection.execute("""
                    SELECT tags.name
                    FROM tags
                    JOIN food_item_tags ON tags.id = food_item_tags.tag_id
                    WHERE food_item_tags.food_item_id = ?
                    """, (item["id"],))

                food_items.append(create_food_item(
                    item["id"],
                    item["name"],
                    item["amount"],
                    item["unit"],
                    item["threshold"],
                    [tag["name"] for tag in tags])
                )

            return food_items
