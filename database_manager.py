import sqlite3
from contextlib import contextmanager

from constants import DATABASE_FILENAME
from data_structs import FoodItem
from helper import make_food_item_list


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


#expects a list of: name: str, amount: float, unit: str, threshold: float, tags: list[str]
    def add_food_items(self, item_list: list[FoodItem]) -> None:

        self.food_item_id = None

        for item in item_list:
            with self.connection() as connection:
                result = connection.execute(
                    """
                    INSERT INTO food_items (name, amount, unit, threshold)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT(name) DO NOTHING
                    RETURNING id
                    """,
                    (item["name"], item["amount"], item["unit"], item["threshold"])
                ).fetchone()

                self.food_item_id = result["id"] if result else None

            for tag in item["tags"]:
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


    def get_food_items(self, ids: list[int] | None = None) -> list[FoodItem]:

        with self.connection() as connection:

            #The CONCAT is needed, because otherwise the tags wont be grouped in one item. Now they get returned as a string with | seperator
            query = """
                SELECT
                    food_items.id,
                    food_items.name,
                    food_items.amount,
                    food_items.unit,
                    food_items.threshold,
                    GROUP_CONCAT(tags.name, '|') AS tags
                FROM food_items
                LEFT JOIN food_item_tags
                    ON food_items.id = food_item_tags.food_item_id
                LEFT JOIN tags
                    ON food_item_tags.tag_id = tags.id
                GROUP BY food_items.id;
            """

            if ids is not None:
                placeholders = ",".join("?" for _ in ids)
                query = " ".join([query, f"SELECT * FROM food_items WHERE id IN ({placeholders})"])
                cursor = connection.execute(query, ids)
            else:
                cursor = connection.execute(query)

            food_items: list[FoodItem] = []

            for row in cursor.fetchall():

                item: FoodItem = {
                        "id": row["id"],
                        "name": row["name"],
                        "amount": row["amount"],
                        "unit": row["unit"],
                        "threshold": row["threshold"],
                        "tags": row["tags"].split("|") if row["tags"] else []
                    }

                food_items.append(item)

            return make_food_item_list(food_items)


    def get_tags_for_food_item(self, food_id: int) -> list[str]:

        with self.connection() as connection:

            result = connection.execute("""
                SELECT tags.name
                FROM tags
                JOIN food_item_tags ON tags.id = food_item_tags.tag_id
                WHERE food_item_tags.food_item_id = ?
                """, (food_id,)).fetchall()

            tags = [tag["name"] for tag in result]

            return tags


#returns tuple(food_item[id], missing amount)
    def generate_shopping_list(self) -> list[tuple[int,int]]:

        with self.connection() as connection:
            result = connection.execute(
                """
                SELECT *
                FROM food_items
                WHERE threshold IS NOT NULL
                AND amount < threshold
                """
            )

        food_items: list[tuple[int,int]] = []

        for item in result.fetchall():
            food_items.append((item["id"], (item["threshold"] - item["amount"])))

        return food_items
