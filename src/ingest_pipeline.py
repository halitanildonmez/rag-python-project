import logging
import pathlib
import hashlib
from file_loader import FileLoader
from text_embedder import TextEmbedder
from chunker import TextChunker
from pathvalidate import sanitize_filepath
from vector_db import VectorDB
from exceptions import IngestError

logger = logging.getLogger(__name__)

class IngestionPipeline:
    def __init__(self):
        self.text_embedder = TextEmbedder()
        self.chunker = TextChunker()
        self.db = VectorDB()

    def verify_path_and_extenison(self, file_path, sanitized_file_path):
        if not file_path.is_file():
            logger.error(f"File {sanitized_file_path} does not exist")
            raise FileNotFoundError(f"File does not exist at the given path: {sanitized_file_path}")
        if not file_path.name.endswith(".pdf"):
            logger.error(f"File {sanitized_file_path} is not a pdf file")
            raise FileNotFoundError(f"File should be a pdf file: {sanitized_file_path}")

    def write_pdf_to_text(self, path, sanitized_file_path):
        try:
            txt_output_path = path.with_suffix(".txt")
            logger.debug(f"Will write to {txt_output_path} from {path.name}")
            file_loader = FileLoader(path=path.name, output_path=txt_output_path.name)
            file_loader.pdf_to_text()
            logger.debug(f"PDF to text file successfully written to {txt_output_path}")
            return file_loader
        except Exception as e:
            logger.error(f"Failed while ingesting the file at {sanitized_file_path} with error: {e}")
            raise IngestError("Failed while ingesting the file") from e

    def create_chunks_and_embeddings(self, file_loader):
        try:
            text = file_loader.read_text()
            chunks = self.chunker.split_document(text)
            embeddings = self.text_embedder.encode_document(chunks)
            return text, chunks, embeddings
        except Exception as e:
            logger.error(f"Failed while ingesting the chunks and embeddings: {e}")
            raise IngestError("Failed to create chunks and embeddings") from e

    def add_to_collection(self, chunks, embeddings):
        try:
            ids = [hashlib.md5(c.encode()).hexdigest() for c in chunks]
            self.db.add_to_collection(chunks, embeddings.tolist(), ids)
            logger.debug(f"Added {len(chunks)} chunks to collection")
        except Exception as e:
            logger.error(f"Failed to save to database: {e}")
            raise IngestError(f"Database write failed: {e}") from e

    def ingest(self, file_path):
        sanitized_file_path = sanitize_filepath(file_path)
        path = pathlib.Path(sanitized_file_path)

        self.verify_path_and_extenison(path, sanitized_file_path)

        file_loader = self.write_pdf_to_text(path, sanitized_file_path)

        text, chunks, embeddings = self.create_chunks_and_embeddings(file_loader)

        self.add_to_collection(chunks, embeddings)
