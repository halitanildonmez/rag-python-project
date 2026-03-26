from src.exceptions import CollectionEmptyError
from vector_db import VectorDB
from text_embedder import TextEmbedder
from llm_agent import LlmAgent
from chunker import TextChunker
import logging
from exceptions import QueryError, EmbeddingError, LLMError

logger = logging.getLogger(__name__)

class QueryPipeline:
    def __init__(self):
        self.db = VectorDB()
        self.text_embedder = TextEmbedder()
        self.chunker = TextChunker()
        self.llm_agent = LlmAgent()

    def query(self, query):
        if not query.strip() or query.strip() == "":
            raise QueryError("Empty query")

        if self.db.get_collection_count() == 0:
            raise CollectionEmptyError("Database is empty")

        try:
            query_embedded = self.text_embedder.encode_document([query]).tolist()
        except Exception as e:
            raise EmbeddingError(f"failed to encode query {e}") from e

        try:
            results = self.db.query_collection(query_embedded)
            relevant_chunks = results["documents"][0]
            context = "\n\n".join(relevant_chunks)
        except Exception as e:
            raise QueryError(f"failed to retrieve context {e}") from e

        try:
            response = self.llm_agent.prompt_agent(prompt, context)
            if "response" not in response:
                raise LLMError("LLM did not return a valid response")
            return response["response"]
        except LLMError as llm_error:
            raise llm_error
        except Exception as e:
            raise LLMError(f"Failed to prompt the llm agent {e}") from e