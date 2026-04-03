import os
import logging
from pymongo import MongoClient
from pymongo.errors import PyMongoError

# -------------------- Logging --------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------- MongoDB Config --------------------
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGO_DB", "audiobooks")

# -------------------- Client --------------------
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db["books"]

# -------------------- CRUD Operations --------------------

def create_book(title, author):
    try:
        result = collection.insert_one({
            "title": title,
            "author": author
        })
        logger.info(f"Book inserted with ID: {result.inserted_id}")
    except PyMongoError as e:
        logger.error(f"Insert failed: {e}")


def list_books():
    try:
        books = collection.find()
        for book in books:
            print(f"{book['_id']} | {book['title']} by {book['author']}")
    except PyMongoError as e:
        logger.error(f"Fetch failed: {e}")


def update_book(book_id, new_title):
    try:
        result = collection.update_one(
            {"_id": book_id},
            {"$set": {"title": new_title}}
        )
        logger.info(f"Updated {result.modified_count} document(s)")
    except PyMongoError as e:
        logger.error(f"Update failed: {e}")


def delete_book(book_id):
    try:
        result = collection.delete_one({"_id": book_id})
        logger.info(f"Deleted {result.deleted_count} document(s)")
    except PyMongoError as e:
        logger.error(f"Delete failed: {e}")