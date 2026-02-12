import pandas as pd
from pathlib import Path
from src.utils.logger import logger

class LoaderService:
    def load_excel(self, file_path: str) -> pd.DataFrame:
        path = Path(file_path)
        if not path.exists():
            logger.error(f"File not found: {file_path}")
            raise FileNotFoundError(f"File not found: {file_path}")
            
        logger.info(f"Loading file: {file_path}")
        if path.suffix == '.xlsx':
            logger.info("Reading the first sheet of the Excel file.")
            # Force Date column to be read as string to prevent wrong date parsing
            return pd.read_excel(path, engine='openpyxl', converters={'Date': str})
            
        elif path.suffix == '.csv':
            return pd.read_csv(path)
        else:
            logger.error(f"Unsupported file format: {path.suffix}")
            raise ValueError(f"Unsupported file format: {path.suffix}")
