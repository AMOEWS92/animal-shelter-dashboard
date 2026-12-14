# animal_shelter.py
import pymongo
from pymongo.errors import PyMongoError

class AnimalShelter:
    """CRUD operations for the AAC animals collection in MongoDB."""

    def __init__(
        self,
        username: str | None = None,
        password: str | None = None,
        host: str = "localhost",
        port: int = 27017,
        db_name: str = "AAC",
        col_name: str = "animals",
    ):
        # Auth is optional locally; if you pass user/pass they'll be used.
        uri = f"mongodb://{host}:{port}"
        if username and password:
            uri = f"mongodb://{username}:{password}@{host}:{port}/?authSource=AAC"

        self.client = pymongo.MongoClient(uri, serverSelectionTimeoutMS=5000)
        self.database = self.client[db_name]
        self.collection = self.database[col_name]

    # C — returns True on success, else raises
    def create(self, data: dict) -> bool:
        if not data:
            raise ValueError("Nothing to save; 'data' is empty.")
        try:
            self.collection.insert_one(data)
            return True
        except PyMongoError as e:
            raise RuntimeError(f"Create failed: {e}")

    # R — returns a list (may be empty)
    def read(self, query: dict | None = None) -> list:
        try:
            return list(self.collection.find(query or {}))
        except PyMongoError as e:
            raise RuntimeError(f"Read failed: {e}")

    # U — returns number of documents modified
    def update(self, query: dict, new_values: dict, many: bool = False) -> int:
        if not query or not new_values:
            raise ValueError("Both 'query' and 'new_values' are required.")
        try:
            update_doc = {"$set": new_values}
            result = (
                self.collection.update_many(query, update_doc)
                if many
                else self.collection.update_one(query, update_doc)
            )
            return result.modified_count
        except PyMongoError as e:
            raise RuntimeError(f"Update failed: {e}")

    # D — returns number of documents deleted
    def delete(self, query: dict, many: bool = False) -> int:
        if not query:
            raise ValueError("'query' is required.")
        try:
            result = (
                self.collection.delete_many(query)
                if many
                else self.collection.delete_one(query)
            )
            return result.deleted_count
        except PyMongoError as e:
            raise RuntimeError(f"Delete failed: {e}")