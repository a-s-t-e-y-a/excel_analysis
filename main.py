import click
from pathlib import Path
from src.core.pipeline import Pipeline
from src.utils.logger import logger

@click.group()
def cli():
    pass

@cli.command()
@click.option('--file', '-f', required=True, type=click.Path(exists=True), help='Path to the Excel file')
def preview(file):
    logger.info(f"Previewing file: {file}")
    from src.services.loading.loader import LoaderService
    loader = LoaderService()
    try:
        df = loader.load_excel(file)
        click.echo(df.head(10).to_string())
    except Exception as e:
        logger.error(f"Error previewing file: {str(e)}")

@cli.command()
@click.option('--file', '-f', type=click.Path(exists=True), help='Path to the Excel file')
@click.option('--platform', '-p', required=True, type=click.Choice(['blinkit', 'zepto', 'flipkart_minutes']), help='Platform name')
@click.option('--month', '-m', help='Filter by month (e.g. January)')
@click.option('--year', '-y', type=int, help='Filter by year (e.g. 2025)')
@click.option('--sku', '-s', help='Filter by SKU Number / Product ID')
def run(file, platform, month, year, sku):
    files_to_process = []
    
    if file:
        files_to_process.append(file)
    else:
        # Auto-detect files in data/raw/{platform}/
        raw_dir = Path(f"data/raw/{platform}")
        if raw_dir.exists():
            files_to_process = list(raw_dir.glob("*.xlsx")) + list(raw_dir.glob("*.csv"))
            
    if not files_to_process:
        logger.warning(f"No files found to process for platform: {platform}")
        return

    logger.info(f"Found {len(files_to_process)} file(s) for {platform}. Starting pipeline...")
    
    mapping_path = f"schemas/mappings/{platform}.json"
    
    try:
        pipeline = Pipeline(platform, mapping_path)
        for f in files_to_process:
            logger.info(f"Processing: {f}")
            pipeline.process(str(f), month=month, year=year, sku=sku)
            
        logger.info(f"Success! Processed files saved to: data/processed/{platform}/")
    except Exception as e:
        import traceback
        logger.error(f"Critical error in pipeline: {str(e)}")
        logger.debug(traceback.format_exc())

if __name__ == '__main__':
    cli()
