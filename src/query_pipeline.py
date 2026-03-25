from vector_db import VectorDB
from text_embedder import TextEmbedder
from chunker import TextChunker
import logging

logger = logging.getLogger(__name__)

class QueryPipeline:
    def __init__(self):
        self.db = VectorDB()
        self.text_embedder = TextEmbedder()
        self.chunker = TextChunker()

    def query(self, query):
        try:
            query_embedded = self.text_embedder.encode_document([query]).tolist()
            results = self.db.query_collection(query_embedded)
            relevant_chunks = results["documents"][0]
            return "\n\n".join(relevant_chunks)
        except Exception as e:
            logger.error(msg=str(e))
            raise e