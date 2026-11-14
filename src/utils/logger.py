import logging
from pathlib import Path

def setup_logger(file_name: str):

    log_dir = Path.home() /"Desktop"/"ecommerce-data-platform"/"src"/"logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_dir / f"{file_name}.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger(__name__)