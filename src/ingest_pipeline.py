import logging
import pathlib
import hashlib
from file_loader import FileLoader
from text_embedder import TextEmbedder
from chunker import TextChunker
from pathvalidate import sanitize_filepath
from vector_db import VectorDB

logger = logging.getLogger(__name__)

class IngestionPipeline:
    def __init__(self):
        self.text_embedder = TextEmbedder()
        self.chunker = TextChunker()
        self.db = VectorDB()

    def ingest(self, file_path):
        sanitized_file_path = sanitize_filepath(file_path)
        path = pathlib.Path(sanitized_file_path)

        if not path.is_file():
            logger.error(f"File {sanitized_file_path} does not exist")
            raise FileNotFoundError(f"File does not exist at the given path: {sanitized_file_path}")
        if not path.name.endswith(".pdf"):
            logger.error(f"File {sanitized_file_path} is not a pdf file")
            raise FileNotFoundError(f"File should be a pdf file: {sanitized_file_path}")

        # convert pdf to text
        try:
            txt_output_path = path.with_suffix(".txt")
            logging.log(logging.INFO, f"Will write to {txt_output_path} from {path.name}")
            file_loader = FileLoader(path=path.name, output_path=txt_output_path.name)
            file_loader.pdf_to_text()
            logging.log(logging.INFO, f"PDF to text file successfully written to {txt_output_path}")
        except Exception as e:
            logger.error(e)
            raise e

        logger.log(logging.INFO, f"convert text and chunks and embeddings")
        try:
            text = file_loader.read_text()
            chunks = self.chunker.split_document(text)
            embeddings = self.text_embedder.encode_document(chunks)
        except Exception as e:
            logger.error(e)
            raise e

        logger.log(logging.INFO, f"Creating the database")
        try:
            ids = [hashlib.md5(c.encode()).hexdigest() for c in chunks]
            self.db.add_to_collection(chunks, embeddings.tolist(), ids)
            logger.info(f"Added {len(chunks)} chunks to collection")
        except Exception as e:
            raise Exception(f"Database write failed: {e}") from e