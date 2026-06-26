import os
import shutil
import yaml
from tqdm import tqdm

from src.utils.logging import get_logger
from src.utils.paths import build_data_path

logger = get_logger(__name__)



# ===========================================================================
#  Orchestrator
# ===========================================================================
def run_data_processing(config):
    """Run the full data-processing pipeline (format)."""
    

    logger.info("ETL pipeline completed successfully.")