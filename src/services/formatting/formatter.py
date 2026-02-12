import json
import pandas as pd
from src.utils.logger import logger

class FormatterService:
    def __init__(self, config_path: str):
        logger.info(f"Loading output formatter configuration from: {config_path}")
        with open(config_path, 'r') as f:
            self.config = json.load(f)
            
    def format_output(self, df: pd.DataFrame) -> pd.DataFrame:
        if df.empty:
            logger.warning("Attempted to format an empty DataFrame.")
            return pd.DataFrame(columns=self.config['columns'])
            
        logger.info("Applying final output formatting...")
        
        # Sort by SKU and raw timestamp first to maintain chronological order
        temp_df = df.copy()
        if 'timestamp' in temp_df.columns:
            temp_df['timestamp'] = pd.to_datetime(temp_df['timestamp'])
            
        sort_cols = []
        if 'product_id' in temp_df.columns: sort_cols.append('product_id')
        if 'timestamp' in temp_df.columns: sort_cols.append('timestamp')
        
        if sort_cols:
            temp_df = temp_df.sort_values(by=sort_cols)
            
            
        final_df = pd.DataFrame()
        internal_keys = self.config.get('internal_keys', {})
        
        for target_col in self.config['columns']:
            source_key = internal_keys.get(target_col)
            
            if target_col in temp_df.columns:
                final_df[target_col] = temp_df[target_col]
            elif source_key and source_key in temp_df.columns:
                final_df[target_col] = temp_df[source_key]
            else:
                final_df[target_col] = ""
                
        return final_df
