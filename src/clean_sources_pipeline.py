from vector_db import VectorDB
import config

def clear_collection():
    db = VectorDB()
    db.clean_collection()