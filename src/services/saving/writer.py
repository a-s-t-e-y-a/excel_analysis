import pandas as pd
from pathlib import Path
from src.utils.logger import logger

class WriterService:
    def save_to_excel(self, df: pd.DataFrame, output_path: str):
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Writing Excel output to: {output_path}")
        df.to_excel(path, index=False, engine='openpyxl')
