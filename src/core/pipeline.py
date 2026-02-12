import pandas as pd
from pathlib import Path
from src.services.loading.loader import LoaderService
from src.services.cleaning.cleaner import CleaningService
from src.services.mapping.mapper import MappingService
from src.services.saving.writer import WriterService

from src.utils.logger import logger

class Pipeline:
    def __init__(self, platform: str, mapping_path: str):
        self.platform = platform
        self.loader = LoaderService()
        self.cleaner = CleaningService()
        self.mapper = MappingService(mapping_path)
        self.writer = WriterService()
        logger.info(f"Initialized pipeline for platform: {platform}")

    def process(self, input_path: str, output_path: str = None, month: str = None, year: int = None, sku: str = None):
        logger.info(f"Starting processing for file: {input_path}")
        
        # 1. Load
        logger.info("Loading data...")
        df = self.loader.load_excel(input_path)
        logger.info(f"Data loaded. Shape: {df.shape}")
        
        # 2. Clean
        logger.info("Cleaning data...")
        df = self.cleaner.sanitize(df)
        
        # 3. Map to standard schema
        logger.info("Mapping to standard schema...")
        df = self.mapper.map_to_schema(df)
        df['platform'] = self.platform
        
        # 4. Platform Specific Post-Processing
        if self.platform.lower() == 'zepto':
            logger.info("Running Zepto-specific post-processing...")
            from src.services.zepto_service.processor import ZeptoProcessor
            processor = ZeptoProcessor()
            df = processor.process_dates(df)
            df = processor.filter_data(df, month=month, year=year, product_id=sku)
            logger.info(f"Zepto processing complete. Shape: {df.shape}")
            
        # 5. Global Formatting
        logger.info("Applying global formatting...")
        from src.services.formatting.formatter import FormatterService
        formatter = FormatterService("schemas/output_config.json")
        df = formatter.format_output(df)
        
        # 6. Save
        if not output_path:
            filename = Path(input_path).stem
            output_path = f"data/processed/{self.platform}/{filename}_standardized.xlsx"
            
        logger.info(f"Saving processed data to: {output_path}")
        self.writer.save_to_excel(df, output_path)
        logger.info("Pipeline processing complete.")
        
        return df
