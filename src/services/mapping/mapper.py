import json
import pandas as pd
from pathlib import Path
from src.utils.logger import logger

class MappingService:
    def __init__(self, mapping_path: str):
        logger.info(f"Loading mapping from: {mapping_path}")
        with open(mapping_path, 'r') as f:
            self.config = json.load(f)
            
    def map_to_schema(self, df: pd.DataFrame) -> pd.DataFrame:
        mappings = self.config.get('mappings', {})
        target_df = pd.DataFrame()
        
        logger.info(f"Applying schema mapping for platform: {self.config.get('platform')}")
        for common_field, candidates in mappings.items():
            for col in candidates:
                if col in df.columns:
                    target_df[common_field] = df[col]
                    break
                    
        return target_df
