from file_loader import FileLoader
from vector_db import VectorDB
from text_embedder import TextEmbedder
from chunker import TextChunker
from llm_agent import LlmAgent
from prompt_generator import generate_prompt
import logging

logger = logging.getLogger(__name__)
# python main.py ingest --pdf path/to/file.pdf
class Orchestrator:
    def __init__(self):
        self.file_loader = FileLoader(path='/Users/halitdonmez/Desktop/workspace/rag-python-project/resources/sample.pdf',
                                      output_path='/Users/halitdonmez/Desktop/workspace/rag-python-project/resources/sample.txt')
        self.vector_db = VectorDB(collection_name="rag-collection")
        self.text_embedder = TextEmbedder()
        self.chunker = TextChunker()
        self.llm_agent = LlmAgent()

    def ingest_file(self):
        self.file_loader.pdf_to_text()
        text = self.file_loader.read_text()
        chunks = self.chunker.split_document(text)
        embeddings = self.text_embedder.encode_document(chunks)
        self.vector_db.add_to_collection(chunks, embeddings)


    def get_context(self, query):
        self.vector_db.get_collection()
        query_embedded = self.text_embedder.encode_document([query]).tolist()
        results = self.vector_db.query_collection(query_embedded)
        relevant_chunks = results["documents"][0]
        return "\n\n".join(relevant_chunks)


    def prompt_agent(self, query):
        try:
            context = self.get_context(query)
            prompt = generate_prompt(query, context)
            return self.llm_agent.prompt_agent(prompt)
        except Exception as e:
            logger.log(msg="Error while prompting", level=logging.ERROR)
            raise e