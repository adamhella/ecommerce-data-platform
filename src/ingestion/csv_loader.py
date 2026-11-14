import pandas as pd
from pathlib import Path
from src.utils.logger import setup_logger

logger = setup_logger("csv_loader")

data_dir = Path.home() /"Desktop"/"ecommerce-data-platform"/"data"/"raw"
data_dir.mkdir(parents=True, exist_ok=True)


def load_csv(file_path: Path) -> pd.DataFrame:
    try:
        logger.info(f'loading data from {file_path.name}')
        data = pd.read_csv(file_path)
        
        logger.info(
            f"{file_path.name} loaded successfully. "
            f"Rows: {len(data)}, Columns: {len(data.columns)}"
        )
        return data
    
    except FileNotFoundError:
        logger.error(f'{file_path.name} not found')
        raise

    except pd.errors.EmptyDataError:
        logger.error(f"CSV file is empty: {file_path}")
        raise

    except pd.errors.ParserError as e:
        logger.error(f"Failed to parse CSV: {e}")
        raise

load_csv(data_dir / "customers_dataset.csv")