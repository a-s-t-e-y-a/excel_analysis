import pandas as pd
from src.utils.logger import logger

class CleaningService:
    def sanitize(self, df: pd.DataFrame) -> pd.DataFrame:
        logger.info("Sanitizing DataFrame: removing empty rows and trimming headers.")
        cleaned_df = df.copy()
        
        # Remove empty rows/cols
        cleaned_df = cleaned_df.dropna(how='all')
        
        # Strip whitespace from headers
        cleaned_df.columns = [str(col).strip() for col in cleaned_df.columns]
        
        return cleaned_df
