import pandas as pd
from src.utils.logger import logger

class ZeptoProcessor:
    def process_dates(self, df: pd.DataFrame) -> pd.DataFrame:
        if 'timestamp' not in df.columns:
            logger.warning("No 'timestamp' column found to process dates.")
            return df
            
        logger.info("Converting timestamp column to datetime objects.")
        
        # Debug: Print raw values
        if 'timestamp' in df.columns:
            logger.info(f"Raw timestamp sample (first 10): {df['timestamp'].unique()[:10]}")
            logger.info(f"Total unique dates: {len(df['timestamp'].unique())}")
            logger.info(f"Timestamp dtype: {df['timestamp'].dtype}")
            
        # Parse string dates with M/D/YYYY format (month first)
        df['timestamp'] = pd.to_datetime(df['timestamp'], format='%m/%d/%Y', errors='coerce')
        
        # Keep as datetime object (will show as YYYY-MM-DD in Excel)
        logger.info(f"Date range after parsing: {df['timestamp'].min()} to {df['timestamp'].max()}")
        logger.info(f"Unique months parsed: {df['timestamp'].dt.to_period('M').unique()[:20]}")
        df['Year / month'] = df['timestamp']
        
        return df

    def filter_data(self, df: pd.DataFrame, month: str = None, year: int = None, product_id: str = None) -> pd.DataFrame:
        filtered_df = df.copy()
        
        if product_id:
            logger.info(f"Filtering by product_id: {product_id}")
            filtered_df = filtered_df[filtered_df['product_id'] == product_id]
            
        if 'timestamp' in filtered_df.columns and not filtered_df.empty:
            if year:
                logger.info(f"Filtering by year: {year}")
                filtered_df = filtered_df[filtered_df['timestamp'].dt.year == year]
            if month:
                logger.info(f"Filtering by month: {month}")
                filtered_df = filtered_df[filtered_df['timestamp'].dt.strftime('%B') == month]
                
        if filtered_df.empty:
            logger.warning("Filtering resulted in an empty DataFrame.")
            
        return filtered_df
