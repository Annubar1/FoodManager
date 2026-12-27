import sqlite3
from contextlib import contextmanager

from constants import DATABASE_FILENAME
from data_structs import FoodItem
from helper import create_food_item, make_food_item_list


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
            if "tags" in item:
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


    def update_food_item(self, food_id: int, name: str | None = None, amount: float | None = None, unit: str | None = None, threshold: float | None = None ):

        updates = {
            "name": name,
            "amount": amount,
            "unit": unit,
            "threshold": threshold
        }

        updates = {key: value for key, value in updates.items() if value is not None}

        if not updates:
            return

        placeholder = ", ".join(f"{key} = ?" for key in updates)

        query = f"""
            UPDATE food_items
            SET {placeholder}
            WHERE id = ?
        """

        values = (*updates.values(), food_id)

        with self.connection() as connection:
            connection.execute(query, values)


    def delete_tag(self, food_id: int, tag: str) -> None:

        tag = tag.upper()

        with self.connection() as connection:
            cursor = connection.execute(
                "SELECT id FROM tags WHERE name = ?",
                (tag,)
            ).fetchone()

            if cursor:
                tag_id = cursor["id"]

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


    def get_food_items(self, ids: list[int] | None = None, name: str | None = None) -> list[FoodItem]:

        with self.connection() as connection:
            #The CONCAT is needed, because otherwise the tags wont be grouped in one item. Now they get returned as a string with | seperator
            start_query = """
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
            """
            end_query = "GROUP BY food_items.id;"

            if ids is not None and ids != []:
                placeholders = ",".join("?" for _ in ids)
                filter_term = f"WHERE food_items.id IN ({placeholders})"
                query = f"{start_query} {filter_term} {end_query}"
                cursor = connection.execute(query, ids)

            elif name is not None:
                filter_term = "WHERE food_items.name LIKE ?"
                query = f"{start_query} {filter_term} {end_query}"
                cursor = connection.execute(query, (f"{name}%",))

            else:
                query = f"{start_query} {end_query}"
                cursor = connection.execute(query)

            food_items: list[FoodItem] = []

            for row in cursor.fetchall():
                tags = row["tags"].split("|") if row["tags"] else []
                item = create_food_item(row["id"], row["name"], row["amount"], row["unit"], row["threshold"], tags)
                food_items.append(item)

            return make_food_item_list(food_items)


    def get_food_items_by_tags(self, filter_tags: list[str]) -> list[FoodItem]:

        if not filter_tags:
                return []

        filter_tags = [tag.upper() for tag in filter_tags]
        placeholders = ",".join("?" for _ in filter_tags)

        query = f"""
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
                GROUP BY food_items.id
                HAVING SUM(
                    CASE WHEN tags.name IN ({placeholders})
                    THEN 1 ELSE 0 END
                ) > 0
            """

        with self.connection() as connection:
            cursor = connection.execute(query, filter_tags)
            food_items: list[FoodItem] = []
            for row in cursor.fetchall():
                tags = row["tags"].split("|") if row["tags"] else []
                item = create_food_item(row["id"], row["name"], row["amount"], row["unit"], row["threshold"], tags)
                food_items.append(item)

            return make_food_item_list(food_items)


#returns list with only items with demands
    def generate_shopping_list(self) -> list[FoodItem]:

        with self.connection() as connection:
            result = connection.execute(
            """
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
                WHERE threshold IS NOT NULL
                AND amount < threshold
                GROUP BY food_items.id;
                """
            )

            food_items: list[FoodItem] = []

            for row in result.fetchall():
                demand = row["amount"] - row["threshold"]
                tags = row["tags"].split("|") if row["tags"] else []
                item = create_food_item(row["id"], row["name"], row["amount"], row["unit"], row["threshold"], tags, demand)
                food_items.append(item)

        return food_items
