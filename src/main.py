import logging
import argparse
import sys
from ingest_pipeline import IngestionPipeline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

def ingest_pipeline(args):
    ingest_pipeline_command = IngestionPipeline()
    ingest_pipeline_command.ingest(args.pdf_file_path)

def main():
    parser = argparse.ArgumentParser(
        prog='RAG Application',
        description='Simple RAG Application',
        epilog='load pdf files and run llm based on their content')

    subparsers = parser.add_subparsers(dest='command')

    ingest_parser = subparsers.add_parser('ingest', help='Ingest a pdf file')
    ingest_parser.add_argument('--pdf-file-path', type=str, required=True)
    ingest_parser.set_defaults(func=ingest_pipeline)

    try:
        args = parser.parse_args()
        args.func(args)
    except Exception as e:
        logger.error(e)
        raise e
    except KeyboardInterrupt:
        sys.exit(130)

if __name__ == '__main__':
    main()

