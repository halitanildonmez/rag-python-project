import logging
import argparse
import sys
from exceptions import RAGError
from ingest_pipeline import IngestionPipeline
from query_pipeline import QueryPipeline
from clean_sources_pipeline import clear_collection

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

def ingest_pipeline(args):
    ingest_pipeline_command = IngestionPipeline()
    ingest_pipeline_command.ingest(args.pdf_file_path)

def query_pipeline(args):
    query_pipeline_command = QueryPipeline()
    answer = query_pipeline_command.query(args.query)
    logger.info(answer)

def clear(args):
    clear_collection()

def main():
    parser = argparse.ArgumentParser(
        prog='RAG Application',
        description='Simple RAG Application',
        epilog='load pdf files and run llm based on their content')

    subparsers = parser.add_subparsers(dest='command')

    ingest_parser = subparsers.add_parser('ingest', help='Ingest a pdf file')
    ingest_parser.add_argument('--pdf-file-path', type=str, required=True)
    ingest_parser.set_defaults(func=ingest_pipeline)

    query_parser = subparsers.add_parser('query', help='Ask a question')
    query_parser.add_argument('query', help='Your question')
    query_parser.set_defaults(func=query_pipeline)

    query_parser = subparsers.add_parser('clear', help='Clean all entries and start new')
    query_parser.set_defaults(func=clear)

    try:
        args = parser.parse_args()
        args.func(args)
    except Exception as e:
        logger.error(f"Application failed to run. Refer to the earlier logs: {e}")
        raise RAGError("Application failed. Refer to the application logs for more details")
    except KeyboardInterrupt:
        sys.exit(130)

if __name__ == '__main__':
    main()

