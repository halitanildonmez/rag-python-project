from vector_db import VectorDB

def clear_collection():
    db = VectorDB()
    db.clean_collection()