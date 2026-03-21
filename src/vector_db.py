import logging

import chromadb

class VectorDB:
    def __init__(self, collection_name):
        self.chroma_client = chromadb.PersistentClient(path='/Users/halitdonmez/Desktop/workspace/rag-python-project/resources')
        self.collection = self.chroma_client.get_or_create_collection(name=collection_name)

    def add_to_collection(self, chunks, embeddings):
        self.collection.add(
            ids=[str(i) for i in range(len(chunks))],
            embeddings=embeddings,
            documents=chunks
        )

    def get_collection(self):
        collections = self.chroma_client.list_collections()
        logging.log(msg=collections, level=logging.INFO)

    def query_collection(self, embeddings, n_results=3):
        return self.collection.query(query_embeddings=embeddings, n_results=n_results)