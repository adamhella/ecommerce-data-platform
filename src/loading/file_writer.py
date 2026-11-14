import pandas as pd
from pathlib import Path
from src.utils.logger import setup_logger
import json

logger = setup_logger("file_writer")

def save_json(data: dict, file_name: str) -> None:
    try:
        file_path = Path("data/raw") / f"{file_name}.json"
        file_path.parent.mkdir(parents=True, exist_ok=True)

        logger.info(f"Saving JSON to {file_path}")

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        logger.info(f"Successfully saved JSON to {file_path}")

    except (OSError, TypeError, ValueError) as e:
        logger.error(f"Failed to save JSON: {e}")
        raise

    
def save_parquet(data: pd.DataFrame, file_path: Path) -> None:
    try:
        logger.info(f"Saving data to {file_path}")

        file_path.parent.mkdir(parents=True, exist_ok=True)

        data.to_parquet(
            file_path,
            compression="snappy",
            index=False
        )

        logger.info(f"Successfully saved {len(data)} rows to {file_path}")

    except (OSError, ImportError) as e:
        logger.error(f"Failed to save Parquet: {e}")
        raise