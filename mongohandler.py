import os
from dotenv import load_dotenv
import pymongo
from pymongo import MongoClient

# Load environment variables from .env file
load_dotenv()

def get_mongo_client() -> MongoClient:
    """
    Creates and returns a MongoDB client using the URI from environment variables.
    """
    uri = os.getenv("MONGODB_URI")
    if not uri:
        raise ValueError("MONGODB_URI not found in environment variables. Please check your .env file.")
    return MongoClient(uri)


def get_collections(client: MongoClient):
    """
    Returns the users and chats collections from the 'pychat' database.
    """
    db = client['pychat']
    return db['users'], db['chats']